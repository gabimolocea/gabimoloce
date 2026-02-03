from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import require_POST, require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from core.models import Subscriber


@require_POST
def subscribe(request):
    """Handle newsletter subscription."""
    email = request.POST.get('email', '').strip()
    subscribe_to_blog = request.POST.get('subscribe_to_blog') == 'true'
    subscribe_to_case_studies = request.POST.get('subscribe_to_case_studies') == 'true'
    
    # Validate email
    if not email:
        return JsonResponse({'error': 'Email is required'}, status=400)
    
    try:
        validate_email(email)
    except ValidationError:
        return JsonResponse({'error': 'Invalid email address'}, status=400)
    
    # Check if at least one subscription type is selected
    if not subscribe_to_blog and not subscribe_to_case_studies:
        return JsonResponse({'error': 'Please select at least one subscription type'}, status=400)
    
    # Create or update subscriber
    subscriber, created = Subscriber.objects.get_or_create(
        email=email,
        defaults={
            'subscribe_to_blog': subscribe_to_blog,
            'subscribe_to_case_studies': subscribe_to_case_studies,
            'is_active': True
        }
    )
    
    if not created:
        # Update existing subscriber
        subscriber.subscribe_to_blog = subscribe_to_blog
        subscriber.subscribe_to_case_studies = subscribe_to_case_studies
        subscriber.is_active = True
        subscriber.save()
        message = 'Subscription preferences updated successfully'
    else:
        message = 'Successfully subscribed'
    
    return JsonResponse({
        'success': True,
        'message': message
    })


@require_http_methods(["GET", "POST"])
def unsubscribe(request, subscriber_id):
    """Handle newsletter unsubscribe."""
    subscriber = get_object_or_404(Subscriber, id=subscriber_id)
    
    if request.method == 'POST':
        subscriber.is_active = False
        subscriber.save()
        return render(request, 'unsubscribe_success.html', {'email': subscriber.email})
    
    return render(request, 'unsubscribe_confirm.html', {'subscriber': subscriber})
