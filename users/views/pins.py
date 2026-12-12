from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from users.services import set_pin, verify_pin

PIN_FIELD_MAP = {
    'app': 'app_pin_hash',
    'impulse': 'impulse_pin_hash',
}


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def update_pin_view(request):
    pin_type = request.data.get('type')
    field_name = PIN_FIELD_MAP.get(pin_type)
    if not field_name:
        return Response({'detail': 'Укажи type: app или impulse.'}, status=status.HTTP_400_BAD_REQUEST)
    raw_pin = str(request.data.get('pin', '')).strip()
    set_pin(request.user, field_name, raw_pin)
    return Response({'type': pin_type, 'is_set': bool(raw_pin)})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def verify_pin_view(request):
    pin_type = request.data.get('type')
    field_name = PIN_FIELD_MAP.get(pin_type)
    if not field_name:
        return Response({'detail': 'Укажи type: app или impulse.'}, status=status.HTTP_400_BAD_REQUEST)
    raw_pin = str(request.data.get('pin', '')).strip()
    is_valid = verify_pin(request.user, field_name, raw_pin)
    if is_valid and pin_type == 'impulse':
        request.session['impulse_unlocked'] = True
    if is_valid and pin_type == 'app':
        request.session['app_unlocked'] = True
    return Response({'type': pin_type, 'is_valid': is_valid})
