# Calendify AI

A custom-built ML model that proposes how to lay out tasks on a 21-slot daily calendar.

## Why this exists

This was my first end-to-end attempt at building a custom machine learning model — designing the input/output representation, generating training data from scratch, choosing an architecture, and tuning the loss. The repo is intentionally a portfolio piece showing both the final approach and the things I tried along the way.

## The problem

A day is encoded as a list of 21 integer slots:

- `0` — empty slot
- `1` — immovable event (e.g. a meeting that can't be rescheduled)
- `2, 3, 4, …` — movable task IDs. Even IDs are unbreakable tasks; odd IDs are breakable ones (so the same odd ID can repeat across non-adjacent slots).

Given a calendar in this form, the model produces a rearranged 21-slot calendar that scores higher under a hand-designed reward — packing tasks together, keeping immovable slots fixed, and avoiding scattered duplicates.

## Approach

Training data is generated synthetically:

1. Random calendars are sampled with an ad-hoc generator that mixes in realistic patterns.
2. For each generated calendar, a simple randomized search shuffles the movable slots and keeps the highest-scoring rearrangement (the `score_calendar` function is the labeling oracle).
3. The pair `(generated calendar, best rearrangement)` becomes one training example.

The final model is small and Transformer-flavored:

- Token embedding over the 21 input slots
- Learned positional embedding added in
- One multi-head self-attention block with residual + layer-norm
- One feed-forward block with residual + layer-norm
- Per-position softmax over 20 task IDs

It's trained with focal loss and class-balanced weights to fight the heavy imbalance toward `0` and `1`.

## Earlier attempts

This was a learning project, so it went through several rewrites:

- **Dense feed-forward net on a flat 50-feature input** — the model couldn't pick up the spatial structure of the calendar.
- **Hand-coded scoring algorithm with no model** — useful as the labeling oracle, but isn't the showcase.
- **Single-file monolithic Transformer** — the same architecture as what's here now, but everything (data generation, scoring, training, inference) lived in one ~400-line file. I split it into modules to make it readable.

## Repo layout

```
.
├── src/
│   ├── utilities.py              # small helpers used by the scorer
│   ├── score_calendar.py         # the reward function / labeling oracle
│   ├── generate_training_data.py # synthetic data generator
│   ├── train.py                  # build, train, save the model
│   └── predict.py                # load the saved model and run inference
├── model/
│   ├── calendar_model.keras      # trained Keras model
│   └── weights.json              # weights exported as JSON (for a JS frontend)
├── requirements.txt
├── LICENSE
└── README.md
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Tested with Python 3.11.

## Running

Inference on the bundled trained model:

```bash
python src/predict.py
```

Retrain from scratch (slow — generates 10k synthetic examples and trains for 10 epochs):

```bash
python src/train.py
```

The trained model and a JSON dump of its weights will be written to `model/`.

## What I'd do differently

- Replace the randomized-search labeling step with a deterministic optimizer or a simple constraint solver — the labels currently have noise from the shuffle, which probably caps how well any model can fit them.
- Hold out a real validation split and tune on it; the current setup just looks at training accuracy.
- Treat the task as sequence-to-sequence with a proper start/end token instead of fixed-length per-slot classification.
