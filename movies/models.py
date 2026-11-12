from django.db import models
from django.contrib.auth import get_user_model


class StreamingChannel(models.Model):
    name = models.CharField(max_length=250)

    def __str__(self):
        return self.name


class Movie(models.Model):
    title = models.CharField(max_length=250)
    subtitle = models.CharField(max_length=250, null=True, blank=True)
    director = models.CharField(max_length=100)
    description = models.CharField(max_length=1000)
    owner = models.ForeignKey(
        get_user_model(),
        on_delete=models.PROTECT,
        default=None,
        null=True,
    )
    streaming_channel = models.ForeignKey(
        StreamingChannel,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
    )

    def __str__(self):
        return self.title
