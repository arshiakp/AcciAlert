from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Notification

@login_required
def notifications_list(request):
    notes = Notification.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'notifications/notifications.html', {'notes': notes})

@login_required
def check_notifications(request):
    """API endpoint to check for unread high-priority notifications."""
    unread_high = Notification.objects.filter(
        user=request.user, 
        priority='high', 
        is_read=False
    ).values('id', 'message')
    
    return JsonResponse({
        'has_high_priority': unread_high.exists(),
        'notifications': list(unread_high)
    })

@login_required
def mark_as_read(request, note_id):
    """API endpoint to mark a specific notification as read."""
    note = Notification.objects.filter(user=request.user, id=note_id).first()
    if note:
        note.is_read = True
        note.save()
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'error'}, status=404)
