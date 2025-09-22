from django.shortcuts import render

def home(request):
    
    """Display the home page"""
    return render(request, 'greetings/home.html')

def greet_person(request, name):
    
    """display personalized greeting page with the given name"""
    context = {
        'name': name
    }
    
    return render(request, 'greetings/greeting.html', context)