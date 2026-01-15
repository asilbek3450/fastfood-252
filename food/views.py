from django.shortcuts import render, redirect
from .models import Category, Product, TableReservation
from django.contrib import messages
import requests
import threading

# TELEGRAM BOT CONFIGURATION
# Replace with your actual credentials
TELEGRAM_BOT_TOKEN = 'YOUR_BOT_TOKEN'
TELEGRAM_CHAT_ID = 'YOUR_CHAT_ID'

def send_telegram_message(message):
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
        payload = {
            'chat_id': TELEGRAM_CHAT_ID,
            'text': message
        }
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Error sending Telegram message: {e}")

def index(request):
    categories = Category.objects.all().prefetch_related('products')
    # Get featured products (e.g., first 3 from each category or just random ones)
    # For simplicity, getting all or slicing in template
    return render(request, 'index.html', {'categories': categories})

def about(request):
    return render(request, 'about.html')

def menu(request):
    # Pass 'all' is_active category logic if needed, or just all categories with their products
    categories = Category.objects.all().prefetch_related('products')
    return render(request, 'menu.html', {'categories': categories})

def book_table(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        persons = request.POST.get('persons')
        date = request.POST.get('date')
        message = request.POST.get('message', '')

        reservation = TableReservation.objects.create(
            name=name,
            phone_number=phone,
            email=email,
            number_of_people=persons,
            date=date,
            message=message
        )

        # Prepare Telegram message
        tg_msg = f"Yangi Joy Band Qilindi!\n\nIsm: {name}\nTelefon: {phone}\nEmail: {email}\nKishi soni: {persons}\nSana: {date}\nXabar: {message}"
        
        # Send message in background to avoid blocking
        threading.Thread(target=send_telegram_message, args=(tg_msg,)).start()

        messages.success(request, 'Sizning joyingiz muvaffaqiyatli band qilindi!')
        return redirect('book_table')

    return render(request, 'book.html')
