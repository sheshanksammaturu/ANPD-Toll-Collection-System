from django.core.files.storage import FileSystemStorage
from django.shortcuts import render

from .models import TollTransaction, VehicleAccount
from .plate_detection import number_plate_detection

TOLL_AMOUNT = 20


def index(request):
    return render(request, "index.html")


def upload_vehicle(request):
    result = None
    message = None
    message_type = None

    if request.method == "POST":
        image = request.FILES.get("vehicle_image")

        if not image:
            message = "Please select a vehicle image."
            message_type = "error"
        else:
            storage = FileSystemStorage()
            filename = storage.save(image.name, image)
            image_path = storage.path(filename)

            vehicle_number = number_plate_detection(image_path)

            if vehicle_number:
                try:
                    account = VehicleAccount.objects.get(
                        vehicle_number=vehicle_number
                    )

                    if account.balance >= TOLL_AMOUNT:
                        account.balance -= TOLL_AMOUNT
                        account.save()

                        TollTransaction.objects.create(
                            vehicle_number=vehicle_number,
                            amount=TOLL_AMOUNT,
                            status="Toll Paid",
                        )

                        message = (
                            f"Toll payment successful for {vehicle_number}. "
                            f"Remaining balance: {account.balance}"
                        )
                        message_type = "success"
                    else:
                        message = (
                            f"Insufficient balance for {vehicle_number}. "
                            f"Current balance: {account.balance}"
                        )
                        message_type = "warning"

                except VehicleAccount.DoesNotExist:
                    message = (
                        f"Vehicle {vehicle_number} is not registered."
                    )
                    message_type = "error"

                result = vehicle_number
            else:
                message = "Number plate could not be detected."
                message_type = "error"

    return render(
        request,
        "upload.html",
        {
            "result": result,
            "message": message,
            "message_type": message_type,
            "toll_amount": TOLL_AMOUNT,
        },
    )
