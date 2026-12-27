# Mission Kernel

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Reliability engineering

I built Mission Kernel to separate a worker’s answer from the decision to accept it. In one workload, the recorder treated each result as a new schedule entry. The wrong count could fail a run even if every decision was correct.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Mission-Kernel-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Mission-Kernel-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/mission-control.md)

## A task can finish before it is settled

A refusal can be the expected outcome. Counting success codes alone loses the relationship between the scenario, the action taken and the action the test required.

![The historical plan had 512 schedule slots and 569 result receipts. A slot could produce several results.](docs/decision.svg)

The public exercise reduces this to two scenarios. One should be allowed and one refused. Replay the same receipt and the result stands. Change the decision under that ID and the receipt goes into quarantine. The operational scheduler stays private.

## One scenario can have several records

A scenario may exercise a group of outcomes. In a documented long run, the planned workload had 512 schedule slots and 569 result receipts. A writer recorded one schedule entry per receipt. Even a perfect set of individual decisions would fail a check expecting one schedule entry per scenario.

### A separate interrupted run

Recovery needs a different check. All 244 recorded terminal decisions matched their expectations before a reported storage error. Three of eight required restart checkpoints were present. A score of 244 out of 244 describes only the observed decisions. It does not establish completion of the planned workload or successful recovery.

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

## Replay a receipt

Save [demo.html](demo.html) with **Download raw file** and open it locally. Choose **Inspect the sample input** to compare the saved cases with the [Python exercise](demo.py).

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

Introduce a duplicate receipt. An exact replay and a different decision under the same identifier should produce different outcomes.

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
