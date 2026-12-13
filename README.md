# Accuknox - Django Trainee Assignment

My solutions for the Django Signals questions and the Rectangle class task.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
```

## Django Signals

All the signal receivers are in `signals_demo/signals.py`. I made a separate management command for each question so you can run it and see the result yourself.

### Q1. Are signals synchronous or asynchronous by default?

Synchronous.

```bash
python manage.py q1_sync
```

The receiver for `SyncDemo` just sleeps for 3 seconds. I time the `save()` call from the caller side and it takes ~3 seconds, so `save()` is stuck waiting until the receiver is done. If signals were async, `save()` would return right away.

### Q2. Do signals run in the same thread as the caller?

Yes.

```bash
python manage.py q2_thread
```

I print `threading.get_ident()` in the caller and inside the receiver. Both print the same thread id.

### Q3. Do signals run in the same DB transaction as the caller?

Yes, by default they do.

```bash
python manage.py q3_transaction
```

I save a `TransactionDemo` inside `transaction.atomic()`. Its `post_save` receiver creates an `AuditLog` row. After that I raise an exception on purpose so the transaction rolls back.

After the rollback both tables have 0 rows, so the receiver's `AuditLog` insert got undone too. If the receiver had been running in its own transaction, that row would still be there. I also print `connection.in_atomic_block` inside the receiver, and it's `True`.

## Rectangle class

It's in `rectangle.py`. You create it with `length` and `width` (both have to be ints, otherwise it raises `TypeError`). When you loop over it, you get the length first and then the width.

```bash
python rectangle.py
```

Output:

```
{'length': 10}
{'width': 5}
```

## Running the tests

```bash
python manage.py test
```

There are tests for all 3 signal questions and for the Rectangle class.
