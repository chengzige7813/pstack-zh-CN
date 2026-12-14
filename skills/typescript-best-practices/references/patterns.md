# TypeScript 模式

`SKILL.md` 中各项规则的代码示例。底层原则与语言无关。参阅 **type-system-discipline** 和 **boundary-discipline** 原则技能。

## 品牌类型

为原始类型添加品牌以避免混用。在边界处验证一次，下游代码信任该类型。

```ts
type AgentId = string & { readonly __brand: "AgentId" };

function isAgentId(input: string): input is AgentId {
  return isUUID(input);
}

function parseAgentId(input: string): AgentId {
  if (!isAgentId(input)) throw new Error(`Invalid agent id: ${input}`);
  return input;
}

function focusAgent(id: AgentId): void {
  /* input is trusted */
}
```

遵循 `readonly __brand: 'X'` 形式，不要另造约定。

## 可辨识联合类型

使用字面量判别字段建模变体。每个变体共享字段名，且字段值唯一，因此类型无法表示不可能的组合。

```ts
// Don't. Boolean + optionals lets contradictory states exist.
type DiffState = { loading: boolean; diff?: GitDiff; error?: string };

// Do. Only valid states exist.
type DiffState =
  | { kind: "loading" }
  | { kind: "ready"; diff: GitDiff }
  | { kind: "error"; error: string };
```

选择一个判别字段名（`kind`、`type` 或 `tag`）并始终保持一致。

## 构造式建模

由合法部分构造类型，而不是用运行时检查限制过于宽泛的类型。

使用可变元组表示非空集合：

```ts
type NonEmpty<T> = [T, ...T[]];

// Don't: T[] plus a length check every caller must repeat
function pickWinner(entries: string[]): string {
  if (entries.length === 0) throw new Error("no entries");
  return entries[Math.floor(Math.random() * entries.length)];
}

// Do: an empty value of the type can't exist
function pickWinner(entries: NonEmpty<string>): string {
  return entries[Math.floor(Math.random() * entries.length)];
}
```

收到普通 `T[]` 时，用守卫收窄一次。之后该事实由类型承载：

```ts
const isNonEmpty = <T>(arr: T[]): arr is NonEmpty<T> => arr.length > 0;
```

偶数长度的数组表示为成对元素：

```ts
type Pairs<T> = [T, T][];
```

时间范围表示为起点加持续时长：

```ts
// Don't: a comment holds the invariant
type TimeRange = { start: Date; end: Date }; // start <= end

// Do: a negative range can't be written; derive end when needed
type TimeRange = { start: Date; durationMs: number };
```

让 `durationMs` 保持普通数字。只有当原始数字可能被传入需要时长的地方时，才按「品牌类型」一节为其添加品牌，不要习惯性添加。选择一种无法构造非法状态的表示方式，再通过上层接口暴露所需读取形式，例如 `pairs.flat()` 或 `rangeEnd()` 辅助函数。

## 最简单的全定义类型

不要把所有类型都强化。当数组上的每种操作都有定义时，保留 `T[]`：

```ts
const sum = (xs: number[]) => xs.reduce((a, b) => a + b, 0); // [] is 0, fine
```

当宽泛类型迫使调用点说谎时再强化类型。信号包括 `!`、`arr[0] as T` 和“理论上不会发生”的异常：

```ts
// Don't: partiality smuggled past the compiler
function newestSession(sessions: Session[]): Session {
  return sessions.at(0)!;
}

// Do: strengthen the input; the assertion disappears
function newestSession(sessions: NonEmpty<Session>): Session {
  return sessions[0];
}
```

另一种全定义签名是将结果放宽为 `Session | undefined`。

## 优先使用 `unknown`，而非 `any`

外部数据一律视为 `unknown`，收窄后再使用。

```ts
// Don't
function handle(input: any) {
  return input.foo.bar;
}

// Do
function handle(input: unknown) {
  if (typeof input === "object" && input !== null && "foo" in input) {
    // narrowed; compiler verifies access
  }
}
```

外部来源包括 RPC payload、`JSON.parse`、`postMessage`、IPC、文件内容、环境变量和数据库结果。

## 先用 schema，再手写守卫

为外部数据逐字段编写类型守卫前，先查找仓库的运行时 schema 库和现有 schema。让一个 schema 负责校验，并从中派生 TypeScript 类型。不要同时维护可能彼此漂移的 schema、重复接口和守卫。

```ts
import { z } from "zod";

const UserSchema = z.object({
  id: z.string().uuid(),
  role: z.enum(["admin", "member"]),
});

type User = z.infer<typeof UserSchema>;

function parseUser(input: unknown): User {
  return UserSchema.parse(input);
}
```

失败属于预期分支时使用 `safeParse`。仓库使用其他 schema 库时，采用等价的类型推导辅助函数。不要仅为一个守卫新增 schema 依赖。本规则优先采用代码库已信任的 schema 系统。

## 不使用 `as` 断言

每个 `as` 都可能导致运行时崩溃。只有类型系统已验证该断言后才允许转换。

```ts
import { z } from "zod";

// Don't
const user = data as User;

// Don't
function isUser(data: unknown): data is User {
  return typeof data === "object" && data !== null && "id" in data;
}

// Do
const userSchema = z.object({ id: z.string(), name: z.string() });
type User = z.infer<typeof userSchema>;

function parseUser(data: unknown): User {
  return userSchema.parse(data);
}
```

先定义类型时，用该类型标注验证器。这样，编译器会拒绝证明范围不足的验证器。从下面的对象中删除 `name` 后，赋值将无法通过编译。

```ts
type User = { id: string; name: string };

const userSchema: z.ZodType<User> = z.object({ id: z.string(), name: z.string() });
```

从现有代码中移除 `as` 时，先查明 TypeScript 无法推导的原因：

- 缺少判别字段：添加判别字段，改用可辨识联合类型。
- 来源类型过宽（例如 `Record<string, unknown>`）：先收窄它。
- 边界未定型：使用负责该数据结构的 schema 解析。仅在没有现有 schema 时新增。
- 确实无法表达：使用品牌类型或 `satisfies`。

## 类型收窄顺序

从优先到兜底：

1. **可辨识联合的 `switch` / `if`。** 编译器会自动收窄类型。
2. **`in` 运算符。** `"key" in obj` 会收窄到包含该键的变体。
3. **`typeof` / `instanceof`。** 用于原始类型和类实例。
4. **用户自定义类型守卫。** 仅当前几种方法不足时使用。
5. **`as` 断言。** 仅在完成校验后使用。

```ts
function area(s: Shape): number {
  if ("radius" in s) return Math.PI * s.radius ** 2; // narrowed to circle
  return s.width * s.height; // narrowed to rect
}
```

## 类型守卫

守卫必须真正验证其声明。虚假的守卫比 `as` 更糟。

```ts
function isCircle(s: Shape): s is Shape & { kind: "circle" } {
  return s.kind === "circle";
}
```

条件允许时，优先使用判别字段收窄。

## 穷尽性

在 `default` 分支中，把判别值赋给 `never` 类型的局部变量。

```ts
// Value-returning switch
function area(s: Shape): number {
  switch (s.kind) {
    case "circle":
      return Math.PI * s.radius ** 2;
    case "rect":
      return s.width * s.height;
    default: {
      const _exhaustive: never = s;
      return _exhaustive;
    }
  }
}

// Void switch
function handle(s: Shape): void {
  switch (s.kind) {
    case "circle":
      drawCircle(s);
      break;
    case "rect":
      drawRect(s);
      break;
    default: {
      const _exhaustive: never = s;
      void _exhaustive;
    }
  }
}
```

返回值的 `switch` 使用返回式写法；语句型 `switch` 使用 `void` 写法。

## 优先使用 `satisfies`，而非 `as`

`satisfies` 可以执行校验，同时不扩大字面量类型。

```ts
// Don't. Widens, loses literal types.
const config = { theme: "dark", cols: 3 } as Config;

// Do. Validates AND preserves literal types.
const config = { theme: "dark", cols: 3 } satisfies Config;
// config.theme is "dark" (literal), not string
```

## 边界校验

在数据进入系统的边界处校验一次，系统内部信任类型。参阅 **boundary-discipline** 原则技能。

- **线格式**（proto、JSON-RPC）：使用 `ignoreUnknownFields` 解析，避免前向兼容变更破坏旧客户端。
- **持久化 JSON：** 使用带版本的 blob，并在解析时用 try/catch 处理异常。
- **不要在调用链深处重复校验。**

## 从 schema 派生类型

`.proto`、OpenAPI 规范、GraphQL schema 或数据库迁移已定义数据结构时，应从生成类型派生，而不是重复定义。

```ts
// Don't. Duplicate shape, drifts when the schema changes.
type CheckSummary = {
  totalCount: number;
  checks: { name: string; status: string }[];
};
function renderChecks(s: CheckSummary) {
  /* ... */
}

// Do. Derive from the generated schema type.
import type { ChecksMessage } from "<generated module>";
function renderChecks(s: Pick<ChecksMessage, "totalCount" | "checks">) {
  /* ... */
}
```

编写新接口前，先考虑使用 `Pick`、`Omit`、`Parameters`、`ReturnType`、`Awaited` 或 `typeof`。

## 对象参数

```ts
// Don't. Swap two args, still compiles.
openFile(uri, {
  startLineNumber: 10,
  startColumn: 1,
  endLineNumber: 10,
  endColumn: 1,
});

// Do. Order-independent, self-documenting.
openFile({
  uri,
  selection: {
    startLineNumber: 10,
    startColumn: 1,
    endLineNumber: 10,
    endColumn: 1,
  },
});
```

热路径中跳过对象参数模式，例如逐帧渲染、分词器、解析器，以及分配成本重要的紧密循环。
