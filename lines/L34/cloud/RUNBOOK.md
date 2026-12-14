# Phase-1 cloud run: runbook (line L34)

**Status: draft. Nothing here has been run on AWS yet.** The template passes `cfn-lint` for us-east-2; the first
real test is the smoke test below.

Local tests of `job.sh` [measured, development container, no bucket]:

| Test | Result |
|---|---|
| Widths 1200 and 600 from an empty work directory (base solution built from scratch, numpy and scipy only) | both VERIFIED by qid34, PASS by the referee's verifier; c = 818 and 409, equal to the certified table |
| Width 4800, solver killed with SIGKILL after its first checkpoint, job restarted | resumed; 4,119,959,465 topplings as in the uninterrupted run; sha256 of E and V equal to the L14 reference outputs and to the hashes in the referee's report; c = 3271, equal to the table |
| Packed identity read back with `sandpile.core.load` | decodes to the same bytes |

Compressed sizes at 4800: identity 0.25 MB, potential 14.7 MB (1.7 bytes per quarter cell, so about 6 GB at 94,200).

What the owner launches, what it costs, and how it stops. No session holds an AWS credential (decision Q31): the
owner pastes two commands into CloudShell; the instance has a role that can write to its own bucket and nothing else.

## What runs

`stack.yaml` creates a private bucket (kept when the stack is deleted), a role for that bucket, a security group
with no inbound rules, and one On-Demand instance. At first boot the instance installs gcc, git, xz, Python with
numpy and scipy, checks out one pinned commit of this repository, and starts `run.sh` as a service. `run.sh` calls
`job.sh`, which for each width:

1. builds the seed (`mkseed_strips.py`),
2. solves with `qid34` (checkpointed; accepted only if range, burning test and certificate all pass),
3. checks V and E with the referee's `verifier/verify.c`,
4. packs the identity in the project's format, measures the cap, hashes everything,
5. copies the result record, logs, identity and potential to the bucket.

A status file is refreshed every 5 minutes. When every width has a result record the instance shuts down, which
terminates it.

## How it stops

| Guard | What it does |
|---|---|
| Job ends | instance shuts down and terminates; disk is deleted; bucket stays |
| Hard limit, `MaxHours` running hours (default 170) | checkpoints and markers are copied to the bucket, then shutdown |
| Project spend limit ($100 a month, set in AWS Settings) | AWS pauses the project and stops the instance; after the limit is raised and the instance started, the job resumes from its checkpoints |
| No inbound ports, no keys | nothing to log in to; debugging is through Session Manager from the console |

Never activate "advanced features" on the account: that removes the spend limit and cannot be undone.

## Cost estimate for the real run [extrapolated]

Prices: us-east-2 On-Demand, AWS price list of 2026-12-11.

| Item | Basis | Cost |
|---|---|---|
| r7i.2xlarge (8 vCPU, 64 GiB) | $0.5292/h x 110 h | $58 |
| 300 GiB gp3 at 250 MB/s | 110 h | $4 |
| Public IPv4, S3 storage for a month | | $1 |
| **Expected** | | **about $63** |
| Ceiling from `MaxHours` = 170 | 170 h | about $97 |

The 110 hours are 103 core-hours for width 94,200 (2.6e13 topplings at 6.5e7 per second, the rate measured in the
development container) plus seeds, verification and packing; 67,200 (38 h) and 47,000 (13 h) run beside it.
Not measured: the solver's speed on this instance type, and the slowdown from three solves sharing four cores. The
toppling count per cell has varied by about 20% between sizes. A plausible range is 90 to 150 hours, $52 to $85.

Memory plan on 64 GiB at 12 bytes per quarter cell: 94,200 needs 37 GiB and 67,200 needs 19 GiB, so they start
together; 47,000 (9 GiB) starts when 67,200 finishes.

## Order of runs

1. **Smoke test** (below): widths 1200 and 600 on a small instance. Proves the account, template, role, checkout,
   upload and self-termination. A few cents.
2. **Rehearsal**: widths 24000 and 19200 on the real instance type, about 3 hours, about $2. It measures what the
   development container cannot: solver speed on this machine, peak memory, and the slowdown from two solves
   running together. Its results must equal the stored identities:

   | Grid | sha256 of the decoded quarter (`sha256_quarter_raw` in the result record) | c |
   |---|---|---|
   | 19200 x 28800 | cc26f4e4697f7d7acbdc9a79a366372131ceafa47fee1572ec8575b40a220a0b | 13083 |
   | 24000 x 36000 | 1c11ef456189f4da71d7b2cefa52b92c753d4fad8594709e7d896ea71706bd53 | 16354 |

   (hashes computed from `lines/L14/data/`; c is that README's "Cap" minus 1.)
3. **Real run**, with the estimate above replaced by one based on the rehearsal's measured speed and memory.

A wrong result cannot pass: every width is accepted only after the independent verifier's PASS. What the first two
steps protect is money, not correctness (a run that dies after 100 hours).

Checks that are not required before step 1 and are replaced or covered by step 2: `qid34` against the stored
identities at 19200 and above; peak memory at scale. `mkseed_strips.py` equals `mkseed.py` byte for byte at 2400
and 4800 (9600 not finished); a seed difference could cost toppling time but cannot change a verified result.

## Smoke test (about 20 minutes, a few cents)

In the AWS console of the project, region Ohio, open CloudShell and paste, with COMMIT replaced by the hash given
by L34:

    curl -sSfO https://raw.githubusercontent.com/pkeppeler/pj-abelian/COMMIT/lines/L34/cloud/stack.yaml

    aws cloudformation deploy --stack-name sandpile-smoke --template-file stack.yaml --capabilities CAPABILITY_IAM --parameter-overrides GitRef=COMMIT Widths="1200 600" InstanceType=t3.medium VolumeGiB=30 MaxHours=1

Then, to read the status (repeat after a few minutes):

    aws cloudformation describe-stacks --stack-name sandpile-smoke --query "Stacks[0].Outputs[?OutputKey=='StatusCommand'].OutputValue" --output text

and paste the command it prints. Expected end state: both widths DONE, "job end: ALL DONE", and the instance gone
from the EC2 console. Clean up:

    aws cloudformation delete-stack --stack-name sandpile-smoke

The smoke bucket is kept by design; empty and remove it by hand from the S3 console once its contents were checked.

## Rehearsal

Same two commands with `--stack-name sandpile-rehearsal` and
`--parameter-overrides GitRef=COMMIT Widths="24000 19200" VolumeGiB=60 MaxHours=8`.

## Real run

Same two commands with `--stack-name sandpile-phase1` and only `GitRef=COMMIT` as a parameter. Start it early
enough in a calendar month to finish inside it: the spend limit is per month.

## Not settled

- Moving the identities from the bucket to GitHub release assets (decision Q21).
- Whether a status file can be made readable without credentials under the account's resource policy.
