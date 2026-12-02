# Accuknox Django Trainee Assessment

This repository contains solutions for both sections of the Django Trainee assignment:

1. **Django Signals** (implemented inside a full Django project via `signals_demo`)
2. **Custom Classes in Python** (`custom_classes.py`)

---

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
```

---

## Topic 1: Django Signals

All signal receivers are registered in `signals_demo/signals.py` (loaded in `signals_demo/apps.py`) using `post_save` on the `Widget` model.

### Question 1: Are Django signals executed synchronously or asynchronously by default?

**Answer:** **Synchronously.**

When `Widget.objects.create(...)` triggers `post_save`, Django dispatches receivers inline and blocks the caller until all receivers finish executing. `widget_created_receiver` sleeps for 1 second (`SIGNAL_DELAY_SECONDS = 1`), and the caller only resumes after the receiver finishes.

Run proof:

```bash
python manage.py question1
```

### Question 2: Do Django signals run in the same thread as the caller?

**Answer:** **Yes.**

By default, Django signals execute in the exact same thread as the caller. Both the management command and the signal receiver log `threading.get_ident()`, showing identical thread IDs.

Run proof:

```bash
python manage.py question2
```

### Question 3: Do Django signals run in the same database transaction as the caller?

**Answer:** **Yes.**

Inside `transaction.atomic()`, creating a `Widget` triggers the `post_save` receiver to insert a `SignalLog` row (which is visible inside the transaction). Raising an exception to roll back the caller's transaction rolls back **both** the `Widget` and the `SignalLog` created by the signal receiver.

Run proof:

```bash
python manage.py question3
```

---

## Topic 2: Custom Classes in Python (`Rectangle`)

Implemented in `custom_classes.py`:

- Validates that `length` and `width` are `int` values on initialization (`TypeError` otherwise).
- Implements `__iter__` to yield `{'length': self.length}` followed by `{'width': self.width}`.

Run example:

```bash
python custom_classes.py
```

---