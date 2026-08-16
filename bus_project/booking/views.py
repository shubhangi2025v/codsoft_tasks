from django.shortcuts import render, redirect, get_object_or_404
from .forms import BookingForm
from .models import Booking


BUS_PRICES = {
    "Pune Express": 350,
    "Mumbai Express": 450,
    "Solapur Express": 300,
    "Hyderabad Express": 500,
}


def home(request):

    message = ""

    if request.method == "POST":

        form = BookingForm(request.POST)

        if form.is_valid():

            booking = form.save(commit=False)

            selected_bus = request.POST.get("bus")

            bus_price = BUS_PRICES.get(selected_bus, 0)

            total_price = bus_price * booking.seats

            booking.bus = selected_bus
            booking.price = total_price

            booking.save()

            message = "Ticket Booked Successfully!"

    else:
        form = BookingForm()

    bookings = Booking.objects.all()

    return render(request, "home.html", {
        "form": form,
        "bookings": bookings,
        "message": message,
    })


def delete_booking(request, id):

    booking = get_object_or_404(Booking, id=id)

    booking.delete()

    return redirect("home")


def download_ticket(request, id):

    booking = get_object_or_404(Booking, id=id)

    return render(request, "ticket.html", {
        "booking": booking
    })
def delete_booking(request, id):
    booking = get_object_or_404(Booking, id=id)
    booking.delete()
    return redirect('home')