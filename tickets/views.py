from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Ticket
from .forms import TicketForm

@login_required
def dashboard_view(request):
    # Role-based logic: Admins see all tickets, normal users see only theirs
    if request.user.is_superuser:
        tickets = Ticket.objects.all().order_by('-created_at')
        role = 'Admin'
    else:
        tickets = Ticket.objects.filter(created_by=request.user).order_by('-created_at')
        role = 'User'
    return render(request, 'dashboard.html', {'tickets': tickets, 'role': role})

@login_required
def create_ticket_view(request):
    if request.method == 'POST':
        # CSRF is automatically verified by Django middleware
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()
            messages.success(request, "Ticket created successfully!")
            return redirect('dashboard')
        else:
            messages.error(request, "There was an error in your submission. Please check the fields.")
    else:
        form = TicketForm()
    
    return render(request, 'create_ticket.html', {'form': form})
