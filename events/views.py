
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.db import IntegrityError, transaction
from .models import Event
from .serializers import EventSerializer


@api_view(["POST"])
def create_event(request):

    eid = request.data.get("eid")

    if eid and Event.objects.filter(eid=eid).exists():
        return Response(
            {"message": "Duplicate event", "duplicate": True},
            status=status.HTTP_200_OK
        )

    serializer = EventSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            {"error": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        with transaction.atomic():
            serializer.save()

        return Response(
            {"message": "Event accepted", "duplicate": False},
            status=status.HTTP_201_CREATED
        )

    except IntegrityError:
        return Response(
            {"message": "Duplicate event", "duplicate": True},
            status=status.HTTP_200_OK
        )

@api_view(["GET"])
def get_event(request, id):

    try:
        event = Event.objects.get(eid=id)

    except Event.DoesNotExist:
        return Response(
            {"error": "Not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = EventSerializer(event)
    return Response(serializer.data)


@api_view(["GET"])
def stats(request):

    return Response({
        s: Event.objects.filter(status=s).count()
        for s in ["pending", "delivered", "failed"]
    })
