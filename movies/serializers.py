from rest_framework import serializers

from .models import StreamingChannel, Movie


class StreamingChannelSerializer(serializers.ModelSerializer):
    class Meta:
        model = StreamingChannel
        fields = ('id', 'name')


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = (
            'id',
            'title',
            'subtitle',
            'director',
            'description',
            'owner',
            'streaming_channel',
        )
        read_only_fields = ('owner',)
