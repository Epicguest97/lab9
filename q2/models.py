from django.db import models

# Create your models here.

class Vote(models.Model):
    good = models.IntegerField(default=0)
    satisfactory = models.IntegerField(default=0)
    bad = models.IntegerField(default=0)

    @classmethod
    def get_votes(cls):
        vote, created = cls.objects.get_or_create(pk=1)
        return vote

    def total_votes(self):
        return self.good + self.satisfactory + self.bad

    def get_percentages(self):
        total = self.total_votes()
        if total == 0:
            return {'good': 0, 'satisfactory': 0, 'bad': 0}
        return {
            'good': round((self.good / total) * 100, 1),
            'satisfactory': round((self.satisfactory / total) * 100, 1),
            'bad': round((self.bad / total) * 100, 1),
        }
