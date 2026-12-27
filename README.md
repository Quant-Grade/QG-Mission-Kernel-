# Mission Kernel

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Reliability engineering

Mission Kernel records a request, dispatch, worker result, independent review and final decision. I wanted to be able to restart a controller without accidentally treating an attempted action as a completed one.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Mission-Kernel-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Mission-Kernel-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/mission-control.md)

## A task can finish before it is settled

A refusal can be the expected outcome. Counting success codes alone loses the relationship between the scenario, the action taken and the action the test required.

![Dispatch → Receipt → Audit → Settlement. Receipt repeated. Decision changed. Quarantine conflict.](docs/decision.svg)

**Historical endurance evidence · isolated test scope.** The design notes describe the wider project. The public exercise isolates one behavior with sample data. Operational inputs and the wider implementation stay private.

The Mission Control Kernel tracks a task as it moves from a sealed request through dispatch, result ingestion, audit and settlement. Its test harness asks whether a scenario reached the expected decision. Its controller asks whether the proposed result should become current. Those questions often have opposite answers.

## One scenario can have several records

A scenario may exercise a group of outcomes. In a documented long run, the planned workload had 512 schedule slots and 569 result receipts. A writer recorded one schedule entry per receipt. Even a perfect set of individual decisions would fail a check expecting one schedule entry per scenario.

An interrupted run makes the distinction concrete. All 244 recorded terminal decisions matched their expectations before a reported storage error. Three of eight required restart checkpoints were present. A score of 244 out of 244 describes only the observed decisions. It does not establish completion of the planned workload or successful recovery.

<details>
<summary>Inspect the responsibilities</summary>

- **Request** · Bind a sealed task to a particular dispatch and persist the attempt.
- **Audit** · Keep the observed result and the independent verdict separately recoverable.
- **Settlement** · Compare the final decision with the scenario expectation and check the resulting state revision.

</details>

## When a provider reply goes missing

A stored request can show that an attempt began without establishing its external effect. A complete request and response can support replay. A partial record needs reconciliation. Automatically repeating an uncertain action risks duplicating the effect the controller was supposed to govern.

## What survived the interruption

The endurance record covers roughly 19½ hours. At each of three cold restarts the controller rebuilt its state and the recorded fingerprint stayed the same. The run ended on a storage error while opening the database for logging. The final review accepted the isolated recovery behavior for the initial use case and left multi-day storage growth unresolved. That distinction is why I keep the interruption in the results.

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 6 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

![Expected refusal — Passed](art/first.svg)

The first run has two scheduled scenarios and three receipts. Count settlements by scenario. Replay the same receipt, then change its decision while keeping its identifier.

![Changed receipt — Quarantine](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| Expected refusal | Passed |
| Retry | Passed |
| Changed receipt | Quarantine |
| Missing decision | Incomplete |
| Wrong outcome | Mismatch |
| Double settlement | Quarantine |

This small settlement model checks a fixed two-scenario plan. It has no access to providers, dispatch queues or a production controller.

**Look closer.** Introduce a duplicate receipt. An exact replay and a different decision under the same identifier should produce different outcomes.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "receipts": [
    [
      "R1",
      "S1",
      "pending"
    ],
    [
      "R2",
      "S1",
      "allow"
    ],
    [
      "R3",
      "S2",
      "refuse"
    ]
  ]
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

</details>

---

Cub Team shows the human and agent responsibilities behind a reviewed result.

**Continue to [Cub Team](https://github.com/Quant-Grade/QG-Cub-Team-)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)
