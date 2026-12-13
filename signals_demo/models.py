from django.db import models


# one model per question so the receivers don't trigger each other

class SyncDemo(models.Model):  # Q1
    name = models.CharField(max_length=100)


class ThreadDemo(models.Model):  # Q2
    name = models.CharField(max_length=100)


class TransactionDemo(models.Model):  # Q3
    name = models.CharField(max_length=100)


class AuditLog(models.Model):
    # the Q3 receiver adds a row here
    message = models.CharField(max_length=255)
