# Document skeletons

All templates share one order: **definition → mechanism / composition → evidence →
boundaries → usage → constraints**. Trim sections for each document type, but never
lead with background or selling points.

## 1. README / project intro

```markdown
# <Project> — <Category>

**<Project> is a <how it runs / scope> <category>: it takes <A> and returns/outputs <B>; when <edge condition> it <behavior>.**

It turns <data/object> into <form> (<step 1> → <step 2> → <step 3>), then <component> does <action> and <result> is <processed>. The system <behavior> when <condition>.

The flow is <form>: <control flow / split of work in one sentence>. Design goal: <one verifiable goal, no slogan>.

---

## Workflow

```text
<input> → <step> → <step> → <output>
                     ↘ <error branch / boundary behavior>
```

## Measured metrics

<eval set / data size, fixed settings:>

| Config | Metric A | Metric B | Notes |
|---|---|---|---|
| <main config> | 0.942 | 2.4% | <resources/environment> |
| <baseline> | 0.808 | 10.8% | baseline |

<Target vs current: metric X about ... (target ...); untested: ...>

---

## Document map

| Content | File |
|---|---|
| Project status / conclusions | [STATUS.md](STATUS.md) |
| Excluded assets and rebuild steps | [DATA/README.md](DATA/README.md) |

## Directory layout

```text
.
├── <dir>   # role
└── <file>  # role
```

## Quick start

> Prerequisites: <dependencies / data / models>.

```powershell
<command 1>   # role → output
<command 2>
```

Cost/latency: <numbers with conditions>.

## Constraints

| Constraint | Reason |
|---|---|
| <setting> | <reason/basis> |

## Copyright / scope of use

<Allowed/not allowed usage, stated as one or two facts.>
```

## 2. Technical design / plan

```markdown
# <Design> — <one line on document scope>

This design describes <system/feature>: <input> → <output>; when <condition> it <behavior>. Audience: <roles>.

## 1. Goals and non-goals

Goals: <verifiable outcomes with metric/condition>.
Non-goals: <what is explicitly out of scope>.

## 2. Composition and flow

<Component table: Component | Responsibility | Input → Output | Dependency>
<Main flow: numbered steps or text flow diagram>

## 3. Interfaces and data

<Interface/file/field table: Name | Type/format | Description | Constraint>

## 4. Key decisions and reasons

| Decision | Reason | Rejected alternative and why |
|---|---|---|
| <choice> | <basis/number> | <alternative> |

## 5. Risks and limitations

<Each: risk/limit → impact → current handling>

## 6. Acceptance criteria

| Item | Criterion | Current status (measured/untested) |
|---|---|---|
```

## 3. Research report

```markdown
# <Topic> research report

This report answers <question>: data comes from <sources/sample size/time range>, with <definition> as scope.

## Summary of conclusions

1. <Conclusion 1 with number>.
2. <Conclusion 2 with number>.
3. <Open / to-be-verified questions>.

## Current state

<By topic: facts, numbers, sources; keep different scopes separate>

## Comparison

| Object | Metric A | Metric B | Condition/scope | Source |
|---|---|---|---|---|

## Limitations

<Sample, scope, missing data>

## Recommendations (optional)

<Recommendation → basis → cost/prerequisite>
```

## 4. Manual / how-to

```markdown
# <Task> manual

This manual explains <task>: for <environment/version>, producing <result>. Prerequisites: <permissions/dependencies/data>.

## Steps

1. <Action>:
   ```powershell
   <command>
   ```
   Output: <expected>. On failure: <error/fallback/log path>.
2. ...

## Parameters

| Parameter | Default | Description |
|---|---|---|

## Common failures

| Symptom | Cause | Handling |
|---|---|---|
```

## 5. Model card / LoRA adapter

```markdown
# <Model/adapter name>

This is the <model type> used by <project/purpose>, with base model <base>. It takes <input> and outputs <output>; at inference it is paired with <service/template>.

<Version role: default deployment / small config / experiment only; resource use.>

## Basic information

| Item | Content |
|---|---|
| Base model |  |
| Parameters / config |  |
| Size |  |
| Training script |  |

## Measured metrics

<Eval set and settings> + table (with baseline)

## Usage

```powershell
<command>
```

## Notes / limits

<Whether weights are in the repo, path conventions, training-data limits, what it must not be used for>
```

## 6. Release notes

```markdown
# <Version> release notes

This version <one sentence: added/fixed/changed> for <scope>.

## Changes

- Added: <feature> (<entry/file>)
- Fixed: <issue> → <behavior change>
- Changed: <old behavior> → <new behavior> (reason)

## Compatibility

<Breaking changes / upgrade steps / data or config migration required>

## Known issues

<Issue → affected scope → workaround>
```
