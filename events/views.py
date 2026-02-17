from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Event, Registration

def event_list(request):
    events = Event.objects.all()
    return render(request, 'events/event_list.html', {'events': events})

def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    is_registered = False
    
    if request.user.is_authenticated:
        is_registered = Registration.objects.filter(user=request.user, event=event).exists()
    
    return render(request, 'events/event_detail.html', {
        'event': event,
        'is_registered': is_registered
    })

@login_required
def register_for_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    
    # Check if event is full
    if event.current_attendees >= event.max_attendees:
        messages.error(request, 'Sorry, this event is full!')
        return redirect('events:event_detail', pk=pk)
    
    # Check if already registered
    if Registration.objects.filter(user=request.user, event=event).exists():
        messages.warning(request, 'You are already registered for this event!')
        return redirect('events:event_detail', pk=pk)
    
    # Create registration
    Registration.objects.create(user=request.user, event=event)
    
    # Update attendee count
    event.current_attendees += 1
    event.save()
    
    messages.success(request, f'Successfully registered for {event.title}!')
    return redirect('events:event_detail', pk=pk)

@login_required
def unregister_from_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    
    try:
        registration = Registration.objects.get(user=request.user, event=event)
        registration.delete()
        
        # Update attendee count
        event.current_attendees -= 1
        event.save()
        
        messages.success(request, f'Successfully unregistered from {event.title}!')
    except Registration.DoesNotExist:
        messages.error(request, 'You are not registered for this event!')
    
    return redirect('events:event_detail', pk=pk)

@login_required
def my_events(request):
    registrations = Registration.objects.filter(user=request.user).select_related('event')
    return render(request, 'events/my_events.html', {'registrations': registrations})