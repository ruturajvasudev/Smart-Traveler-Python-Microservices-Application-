import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os

load_dotenv()

def send_welcome_email(to_email: str, name: str):
    print("Loaded EMAIL_HOST:", os.getenv("EMAIL_HOST"))

    msg = MIMEMultipart("alternative")
    msg["Subject"] = "Welcome to Smart Travel!"
    msg["From"] = os.getenv("EMAIL_FROM")
    msg["To"] = to_email

    html = f"""
    <html>
  <head>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Great+Vibes&display=swap" rel="stylesheet">
    <link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Eczar:wght@400..800&display=swap" rel="stylesheet">
    <style>
      body {{
        font-family: Arial, sans-serif;
        background-color: #f9f9f9;
        padding: 20px;
         margin: 0;
  padding: 0;
  height: 100%;
      }}
      .header {{
        text-align: center;
      }}
      .welcome {{
        font-family: 'Great Vibes', cursive;
        font-size: 48px;
        color: #2c3e50;
        margin-top: 20px;
      }}
      .content {{
        font-family: "Eczar", serif;
        font-size: 18px;
        color: #333;
        margin-top: 20px;
        line-height: 1.6;
      }}
      .btnstyle{{
        font-family: 'Great Vibes', cursive;
        font-size: 22px;
        padding-left: 80px;
        padding-right: 80px;
        padding-top: 15px;
        padding-bottom: 15px;
        font-weight: bolder;
      }}
  

.background-container {{
  background-image: url('https://www.stjohnsmag.com/uploads/7/8/2/2/7822260/travel-dreams-april-2020-adobestock-208717161_orig.jpg');
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 20px;
  box-sizing: border-box;
}}

.overlay-box {{
  background: rgba(255, 255, 255, 0.6);
  backdrop-filter: blur(10px);
  padding: 40px;
  border-radius: 15px;
  max-width: 800px;
  width: 100%;
  box-shadow: 0 0 20px rgba(0,0,0,0.2);
  overflow: auto;
}}


    </style>
  </head>
  <body>
  <div class="background-container">
    <div class="overlay-box">
      <div class="header">
        <div class="welcome">Welcome</div>
      </div>
      <div class="content">
        <p>Welcome to your home away from home, {name}!</p>
        <p>We’re so happy you arrived safely, and hope you had no troubles in your travels here.</p>
        <p>This Welcome Binder is packed full of useful and fun information! We encourage you to flip through it, as you’ll find more details about the property, the community, and fun local things to do during your stay.</p>
        <p>If you have any questions, feel free to reach out to us anytime.</p>
        <p>In the back of the binder, you’ll find checkout policies and how to wrap up your stay.</p>
        <p>We hope you love your visit and book with us again!</p>
        <p><strong>Enjoy your stay.</strong></p>
        <p>P.S. Don’t forget to sign our Guest Book!</p>
        <center><br>
          <div class="btnstyle btn btn-lg btn-warning">Let's Start!</div>
        </center>
      </div>
    </div>
  </div>
</body>

</html>

    """
    msg.attach(MIMEText(html, "html"))

    with smtplib.SMTP(os.getenv("EMAIL_HOST"), int(os.getenv("EMAIL_PORT"))) as server:
        server.starttls()
        server.login(os.getenv("EMAIL_USER"), os.getenv("EMAIL_PASS"))
        server.sendmail(msg["From"], to_email, msg.as_string())
