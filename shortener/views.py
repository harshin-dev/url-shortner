from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import URL
import json
import qrcode
import io
from PIL import Image

def index(request):
    return render(request, 'shortener/index.html')

@csrf_exempt
def shorten_url(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        original_url = data.get('url')
        custom_code = data.get('custom_code', '').strip()
        
        if not original_url.startswith(('http://', 'https://')):
            original_url = 'https://' + original_url
        
        try:
            if custom_code:
                if URL.objects.filter(short_code=custom_code).exists():
                    return JsonResponse({'error': 'Custom code already exists'}, status=400)
                url_obj = URL.objects.create(original_url=original_url, short_code=custom_code, is_custom=True)
            else:
                url_obj, created = URL.objects.get_or_create(original_url=original_url)
            
            short_url = f"{request.build_absolute_uri('/')[:-1]}/{url_obj.short_code}"
            return JsonResponse({
                'short_url': short_url,
                'short_code': url_obj.short_code
            })
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

def redirect_url(request, short_code):
    url_obj = get_object_or_404(URL, short_code=short_code)
    return redirect(url_obj.original_url)

def generate_qr(request, short_code):
    url_obj = get_object_or_404(URL, short_code=short_code)
    short_url = f"{request.build_absolute_uri('/')[:-1]}/{url_obj.short_code}"
    
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(short_url)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)
    
    response = HttpResponse(buffer.getvalue(), content_type='image/png')
    response['Content-Disposition'] = f'attachment; filename="{short_code}_qr.png"'
    return response

def manage_urls(request):
    urls = URL.objects.all().order_by('-created_at')
    return render(request, 'shortener/manage.html', {'urls': urls})

@csrf_exempt
def delete_url(request, short_code):
    if request.method == 'DELETE':
        url_obj = get_object_or_404(URL, short_code=short_code)
        url_obj.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'error': 'Method not allowed'}, status=405)