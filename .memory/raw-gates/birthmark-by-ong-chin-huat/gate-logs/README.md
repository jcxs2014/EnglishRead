# birthmark-by-ong-chin-huat · T3 门禁原始输出（存档说明）

> 2026-12-06 归档。原落点误放在 `.memory/` 根目录（未被 gitignore，显示为 `??`），
> 现按规则归位到 `.memory/raw-gates/<slug>/gate-logs/`。

## 文件与口径

| 文件 | 时点 | 内容 | 当时结论 |
|---|---|---|---|
| `gate-143022-early.out` | 12-06 14:22 | `gate.sh` 全量（T3 开始前快照） | EXIT=0；引语跳过 797 |
| `gate-1835-final.out` | 12-06 18:35 | `gate.sh` 全量（收口时） | EXIT=0；引语跳过 796 |
| `verbatim-full.out` | 12-06 15:51 | `quotes.py verbatim --full` | 315/315（100%） |
| `fragments.out` | 12-06 15:51 | `verify_fragments_indep.py` | 295 引语 / 336 片段 / MISS 0 |
| `quotes-full.out` | 12-06 15:51 | `quotes.py full` | 整串命中 48 / 查无 0 |
| `overview-full.out` | 12-06 15:51 | `overview.py full` | A 48 命中 / B 48 对 / C 0 / E 0 |
| `overview-quotes.out` | 12-06 15:51 | `overview.py quotes` | 48/48 |
| `order-before-fix.out` | 12-06 15:51 | `structure.py order`（**修复前**） | ❌ ch31 原句 2 在原句 1 之前；缺陷 1 章 |
| `order-after-fix.out` | 12-06 22:05 | `structure.py order`（**修复后复跑**） | 缺陷 0 章 / 不可判定 0 章 |

## 必须交代的一点

`order-before-fix.out` 里那 1 章缺陷**是真缺陷，且已修复**：ch31 `the transaction.md` 的引语块顺序倒置，
按原文顺序重排并重编号后复跑（`order-after-fix.out`）为 0 缺陷。修复本身的记录在
`.memory/review-ledger.md` 的 T3 行（「章内 3 阻断（ch31 块序…）」）与收口 commit `5d6b3671a`。

⇒ 两个文件都在档，**不要把 `order-before-fix.out` 当作书的当前状态**；当前状态看 `order-after-fix.out`

## 两处口径差异（存档时核对，非缺陷）

- `gate-143022-early.out` 与 `gate-1835-final.out` 唯一差异：引语「跳过」797 vs 796（时间不同导致的抽样/计数边界），其余逐字相同
- `order-before-fix.out` 与 `order-after-fix.out` 是**同一命令的修复前/后**，不是同一时点重复跑
