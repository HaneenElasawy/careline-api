donation_request_email = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Blood Donation Booking Confirmation</title>
<style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            margin: 0;
            padding: 0;
        }}
        .email-container {{
            max-width: 600px;
            margin: 0 auto;
            background-color: #ffffff;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        }}
        .header {{
            text-align: center;
            padding: 20px 0;
        }}
        .header img {{
            max-width: 150px;
        }}
        .content {{
            padding: 20px;
            text-align: center;
        }}
        .content h1 {{
            color: #d9534f;
            font-size: 24px;
            margin-bottom: 20px;
       }}
        .content p {{
            color: #333333;
            font-size: 16px;
            line-height: 1.6;
        }}
        .details {{
            text-align: left;
            background-color: #f9f9f9;
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
       }}
        .details p {{
            margin: 10px 0;
            color: #555555;
       }}
        .cta-button {{
            display: inline-block;
            margin: 20px 0;
            padding: 12px 24px;
            background-color: #d9534f;
            color: #ffffff;
            text-decoration: none;
            border-radius: 5px;
            font-size: 16px;
       }}
        .footer {{
            text-align: center;
            padding: 20px;
            font-size: 14px;
            color: #777777;
        }}
        .footer a {{
            color: #d9534f;
            text-decoration: none;
        }}
    </style>
</head>
<body>
    <div class="email-container">
        <div class="header">
            <img src="https://static.vecteezy.com/system/resources/previews/005/639/060/non_2x/male-volunteers-donate-blood-donate-blood-world-blood-donor-day-health-care-man-holding-heart-for-flat-cartoon-illustration-free-vector.jpg" alt="Blood Donation App Logo">
        </div>
        <div class="content">
            <h1>Your Blood Donation Booking Confirmation</h1>
            <p>Thank you for scheduling your blood donation appointment. Your contribution is invaluable and will help save lives.</p>
            
            <div class="details">
                <p><strong>Appointment Date:</strong> {appointment_date}</p>
                <p><strong>Request Date:</strong> {request_date}</p>
                <p><strong>Blood type:</strong> {blood_type}</p>
                <p><strong>Hospital:</strong> {hospital}</p>
            </div>

            <p>If you need to reschedule or cancel your appointment, please click the button below:</p>
            <a href="" class="cta-button">Manage Booking</a>

            <p>If you have any questions or need assistance, feel free to reach out to us at <a href="Blood.Donnation.App@gmail.com">Blood.Donnation.App@gmail.com</a>.</p>
        </div>
        <div class="footer">
            <p>&copy; 2023 Your Blood Donation App. All rights reserved.</p>
            <p><a href="">Privacy Policy</a> | <a href="">Terms of Service</a></p>
        </div>
    </div>
</body>
</html>

"""


signup_email = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Welcome to Our Blood Donation Community</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            margin: 0;
            padding: 0;
        }}
        .email-container {{
            max-width: 600px;
            margin: 0 auto;
            background-color: #ffffff;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        }}
        .header {{
            text-align: center;
            padding: 20px 0;
        }}
        .header img {{
            max-width: 150px;
        }}
        .content {{
            padding: 20px;
            text-align: center;
        }}
        .content h1 {{
            color: #d9534f;
            font-size: 24px;
            margin-bottom: 20px;
        }}
        .content p {{
            color: #333333;
            font-size: 16px;
            line-height: 1.6;
        }}
        .details {{
            text-align: left;
            background-color: #f9f9f9;
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
        }}
        .details p {{
            margin: 10px 0;
            color: #555555;
        }}
        .cta-button {{
            display: inline-block;
            margin: 20px 0;
            padding: 12px 24px;
            background-color: #d9534f;
            color: #ffffff;
            text-decoration: none;
            border-radius: 5px;
            font-size: 16px;
        }}
        .footer {{
            text-align: center;
            padding: 20px;
            font-size: 14px;
            color: #777777;
        }}
        .footer a {{
            color: #d9534f;
            text-decoration: none;
        }}
    </style>
</head>
<body>
    <div class="email-container">
        <div class="header">
            <img src="https://static.vecteezy.com/system/resources/previews/005/639/060/non_2x/male-volunteers-donate-blood-donate-blood-world-blood-donor-day-health-care-man-holding-heart-for-flat-cartoon-illustration-free-vector.jpg" alt="Blood Donation App Logo">
        </div>
        <div class="content">
            <h1>Welcome to Our Blood Donation Community!</h1>
            <p>Thank you for signing up! Your generosity can help save lives. We're excited to have you on board.</p>
            
            <div class="details">
                <p><strong>Name:</strong> {name}</p>
                <p><strong>Email:</strong> {email}</p>
                <p><strong>Blood Type:</strong> {blood_type}</p>
                <p><strong>Location:</strong> {location}</p>
            </div>

            <p>Start your journey today by exploring donation opportunities near you.</p>

            <p>If you have any questions, feel free to reach out to us at <a href="Blood.Donnation.App@gmail.com">Blood.Donnation.App@gmail.com</a>.</p>
        </div>
        <div class="footer">
            <p>&copy; 2023 Your Blood Donation App. All rights reserved.</p>
            <p><a href="">Privacy Policy</a> | <a href="">Terms of Service</a></p>
        </div>
    </div>
</body>
</html>
"""


donation_patient_request_email = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Blood Donation Booking Confirmation</title>
<style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            margin: 0;
            padding: 0;
        }}
        .email-container {{
            max-width: 600px;
            margin: 0 auto;
            background-color: #ffffff;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        }}
        .header {{
            text-align: center;
            padding: 20px 0;
        }}
        .header img {{
            max-width: 150px;
        }}
        .content {{
            padding: 20px;
            text-align: center;
        }}
        .content h1 {{
            color: #d9534f;
            font-size: 24px;
            margin-bottom: 20px;
       }}
        .content p {{
            color: #333333;
            font-size: 16px;
            line-height: 1.6;
        }}
        .details {{
            text-align: left;
            background-color: #f9f9f9;
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
       }}
        .details p {{
            margin: 10px 0;
            color: #555555;
       }}
        .cta-button {{
            display: inline-block;
            margin: 20px 0;
            padding: 12px 24px;
            background-color: #d9534f;
            color: #ffffff;
            text-decoration: none;
            border-radius: 5px;
            font-size: 16px;
       }}
        .footer {{
            text-align: center;
            padding: 20px;
            font-size: 14px;
            color: #777777;
        }}
        .footer a {{
            color: #d9534f;
            text-decoration: none;
        }}
    </style>
</head>
<body>
    <div class="email-container">
        <div class="header">
            <img src="https://static.vecteezy.com/system/resources/previews/005/639/060/non_2x/male-volunteers-donate-blood-donate-blood-world-blood-donor-day-health-care-man-holding-heart-for-flat-cartoon-illustration-free-vector.jpg" alt="Blood Donation App Logo">
        </div>
        <div class="content">
            <h1>Your Blood Donation Booking Confirmation</h1>
            <p>Thank you for scheduling your blood donation appointment. Your contribution is invaluable and will help save lives.</p>
            
            <div class="details">
                <p><strong>Appointment Date:</strong> {appointment_date}</p>
                <p><strong>Request Date:</strong> {request_date}</p>
                <p><strong>Blood type:</strong> {blood_type}</p>
                <p><strong>Hospital:</strong> {hospital}</p>
            </div>

            <p>If you need to reschedule or cancel your appointment, please click the button below:</p>
            <a href="" class="cta-button">Manage Booking</a>

            <p>If you have any questions or need assistance, feel free to reach out to us at <a href="Blood.Donnation.App@gmail.com">Blood.Donnation.App@gmail.com</a>.</p>
        </div>
        <div class="footer">
            <p>&copy; 2023 Your Blood Donation App. All rights reserved.</p>
            <p><a href="">Privacy Policy</a> | <a href="">Terms of Service</a></p>
        </div>
    </div>
</body>
</html>

"""


request_done_email = """
<!-- Booking Confirmed (Done) -->
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Blood Donation Confirmation</title>
<style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            margin: 0;
            padding: 0;
        }}
        .email-container {{
            max-width: 600px;
            margin: 0 auto;
            background-color: #ffffff;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        }}
        .header {{
            text-align: center;
            padding: 20px 0;
        }}
        .header img {{
            max-width: 150px;
        }}
        .content {{
            padding: 20px;
            text-align: center;
        }}
        .content h1 {{
            color: #d9534f;
            font-size: 24px;
            margin-bottom: 20px;
       }}
        .content p {{
            color: #333333;
            font-size: 16px;
            line-height: 1.6;
        }}
        .details {{
            text-align: left;
            background-color: #f9f9f9;
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
       }}
        .details p {{
            margin: 10px 0;
            color: #555555;
       }}
        .cta-button {{
            display: inline-block;
            margin: 20px 0;
            padding: 12px 24px;
            background-color: #d9534f;
            color: #ffffff;
            text-decoration: none;
            border-radius: 5px;
            font-size: 16px;
       }}
        .footer {{
            text-align: center;
            padding: 20px;
            font-size: 14px;
            color: #777777;
        }}
        .footer a {{
            color: #d9534f;
            text-decoration: none;
        }}
    </style>
</head>
<body>
    <div class="email-container">
        <div class="header">
            <img src="https://static.vecteezy.com/system/resources/previews/005/639/060/non_2x/male-volunteers-donate-blood-donate-blood-world-blood-donor-day-health-care-man-holding-heart-for-flat-cartoon-illustration-free-vector.jpg" alt="Confirmation">
        </div>
        <div class="content">
            <h1>Thank You for Your Donation!</h1>
            <p>Your blood donation was successful. You have earned <strong>10 points</strong> which you can use to redeem products.</p>
            <a href="redeem_link" class="cta-button">Redeem Points</a>
        </div>
            <div class="details">
                <p><strong>Appointment Date:</strong> {appointment_date}</p>
                <p><strong>Request Date:</strong> {request_date}</p>
                <p><strong>Blood type:</strong> {blood_type}</p>
                <p><strong>Hospital:</strong> {hospital}</p>
            </div>
    </div>
</body>
</html>
"""


request_canceld_hospital_email = """
<!-- Booking Canceled by Hospital -->
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Blood Donation Canceled by Hospital</title>
<style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            margin: 0;
            padding: 0;
        }}
        .email-container {{
            max-width: 600px;
            margin: 0 auto;
            background-color: #ffffff;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        }}
        .header {{
            text-align: center;
            padding: 20px 0;
        }}
        .header img {{
            max-width: 150px;
        }}
        .content {{
            padding: 20px;
            text-align: center;
        }}
        .content h1 {{
            color: #d9534f;
            font-size: 24px;
            margin-bottom: 20px;
       }}
        .content p {{
            color: #333333;
            font-size: 16px;
            line-height: 1.6;
        }}
        .details {{
            text-align: left;
            background-color: #f9f9f9;
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
       }}
        .details p {{
            margin: 10px 0;
            color: #555555;
       }}
        .cta-button {{
            display: inline-block;
            margin: 20px 0;
            padding: 12px 24px;
            background-color: #d9534f;
            color: #ffffff;
            text-decoration: none;
            border-radius: 5px;
            font-size: 16px;
       }}
        .footer {{
            text-align: center;
            padding: 20px;
            font-size: 14px;
            color: #777777;
        }}
        .footer a {{
            color: #d9534f;
            text-decoration: none;
        }}
    </style>
</head>
<body>
    <div class="email-container">
        <div class="header">
            <img src="https://static.vecteezy.com/system/resources/previews/005/639/060/non_2x/male-volunteers-donate-blood-donate-blood-world-blood-donor-day-health-care-man-holding-heart-for-flat-cartoon-illustration-free-vector.jpg" alt="Hospital Cancellation">
        </div>
        <div class="content">
            <h1>Appointment Canceled</h1>
            <p>Unfortunately, your appointment has been canceled by the hospital due to unforeseen circumstances. Please book a new appointment.</p>
            <a href="booking_link" class="cta-button">Book Again</a>
        </div>
            <div class="details">
                <p><strong>Appointment Date:</strong> {appointment_date}</p>
                <p><strong>Request Date:</strong> {request_date}</p>
                <p><strong>Blood type:</strong> {blood_type}</p>
                <p><strong>Hospital:</strong> {hospital}</p>
            </div>
    </div>
</body>
</html>

"""


request_canceld_user_email = """
<!-- Booking Canceled by User -->
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Blood Donation Canceled</title>
<style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            margin: 0;
            padding: 0;
        }}
        .email-container {{
            max-width: 600px;
            margin: 0 auto;
            background-color: #ffffff;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        }}
        .header {{
            text-align: center;
            padding: 20px 0;
        }}
        .header img {{
            max-width: 150px;
        }}
        .content {{
            padding: 20px;
            text-align: center;
        }}
        .content h1 {{
            color: #d9534f;
            font-size: 24px;
            margin-bottom: 20px;
       }}
        .content p {{
            color: #333333;
            font-size: 16px;
            line-height: 1.6;
        }}
        .details {{
            text-align: left;
            background-color: #f9f9f9;
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
       }}
        .details p {{
            margin: 10px 0;
            color: #555555;
       }}
        .cta-button {{
            display: inline-block;
            margin: 20px 0;
            padding: 12px 24px;
            background-color: #d9534f;
            color: #ffffff;
            text-decoration: none;
            border-radius: 5px;
            font-size: 16px;
       }}
        .footer {{
            text-align: center;
            padding: 20px;
            font-size: 14px;
            color: #777777;
        }}
        .footer a {{
            color: #d9534f;
            text-decoration: none;
        }}
    </style>
</head>
<body>
    <div class="email-container">
        <div class="header">
            <img src="https://static.vecteezy.com/system/resources/previews/005/639/060/non_2x/male-volunteers-donate-blood-donate-blood-world-blood-donor-day-health-care-man-holding-heart-for-flat-cartoon-illustration-free-vector.jpg" alt="Cancellation">
        </div>
        <div class="content">
            <h1>Booking Canceled</h1>
            <p>You have successfully canceled your blood donation appointment. You can always reschedule when you're ready.</p>
            <a href="reschedule_link" class="cta-button">Reschedule</a>
        </div>
            <div class="details">
                <p><strong>Appointment Date:</strong> {appointment_date}</p>
                <p><strong>Request Date:</strong> {request_date}</p>
                <p><strong>Blood type:</strong> {blood_type}</p>
                <p><strong>Hospital:</strong> {hospital}</p>
            </div>
    </div>
</body>
</html>

"""


response_done_take_blood_request ="""
<!-- Blood Request Fulfilled Email -->
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Blood Request Fulfilled</title>
<style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            margin: 0;
            padding: 0;
        }}
        .email-container {{
            max-width: 600px;
            margin: 0 auto;
            background-color: #ffffff;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        }}
        .header {{
            text-align: center;
            padding: 20px 0;
        }}
        .header img {{
            max-width: 150px;
        }}
        .content {{
            padding: 20px;
            text-align: center;
        }}
        .content h1 {{
            color: #5cb85c;
            font-size: 24px;
            margin-bottom: 20px;
       }}
        .content p {{
            color: #333333;
            font-size: 16px;
            line-height: 1.6;
        }}
        .details {{
            text-align: left;
            background-color: #f9f9f9;
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
       }}
        .details p {{
            margin: 10px 0;
            color: #555555;
       }}
        .footer {{
            text-align: center;
            padding: 20px;
            font-size: 14px;
            color: #777777;
        }}
        .footer a {{
            color: #5cb85c;
            text-decoration: none;
        }}
    </style>
</head>
<body>
    <div class="email-container">
        <div class="header">
            <img src="https://static.vecteezy.com/system/resources/previews/005/639/060/non_2x/male-volunteers-donate-blood-donate-blood-world-blood-donor-day-health-care-man-holding-heart-for-flat-cartoon-illustration-free-vector.jpg" alt="Confirmation">
        </div>
        <div class="content">
            <h1>Your Blood Request Has Been Fulfilled!</h1>
            <p>We are happy to inform you that your request for blood has been successfully completed.</p>
        </div>
        <div class="details">
            <p><strong>Appointment Date:</strong> {appointment_date}</p>
            <p><strong>Request Date:</strong> {request_date}</p>
            <p><strong>Blood type:</strong> {blood_type}</p>
            <p><strong>Hospital:</strong> {hospital}</p>
        </div>
    </div>
</body>
</html>
"""