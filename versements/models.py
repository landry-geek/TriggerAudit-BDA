from django.db import models
from clients.models import Client


class Versement(models.Model):

    num_versement = models.AutoField(primary_key=True)

    num_cheque = models.CharField(
        max_length=50
    )

    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE
    )

    montant = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['num_cheque', 'client'],
                name='unique_cheque_par_client'
            )
        ]

    def __str__(self):
        return str(self.num_versement)