from ibmcloudant.cloudant_v1 import CloudantV1
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
from ibm_cloud_sdk_core import ApiException

from config import (
    CLOUDANT_APIKEY,
    CLOUDANT_URL,
    CLOUDANT_DB
)

# -----------------------------
# Validate Environment Variables
# -----------------------------
if not CLOUDANT_APIKEY:
    raise ValueError("CLOUDANT_APIKEY is missing. Check your .env file.")

if not CLOUDANT_URL:
    raise ValueError("CLOUDANT_URL is missing. Check your .env file.")

if not CLOUDANT_DB:
    raise ValueError("CLOUDANT_DB is missing. Check your .env file.")


# -----------------------------
# Cloudant Client
# -----------------------------
authenticator = IAMAuthenticator(CLOUDANT_APIKEY)

client = CloudantV1(authenticator=authenticator)
client.set_service_url(CLOUDANT_URL)


# -----------------------------
# Create Database
# -----------------------------
def create_database():

    try:

        client.put_database(
            db=CLOUDANT_DB
        ).get_result()

        print("Database created successfully.")

    except ApiException as e:

        if e.code == 412:
            print("Database already exists.")
        else:
            raise


# -----------------------------
# Save Appointment
# -----------------------------
def save_appointment(data):

    response = client.post_document(
        db=CLOUDANT_DB,
        document=data
    ).get_result()

    return response


# -----------------------------
# Get Appointments
# -----------------------------
def get_appointments():

    response = client.post_all_docs(
        db=CLOUDANT_DB,
        include_docs=True
    ).get_result()

    appointments = []

    for row in response["rows"]:

        if "doc" in row:
            appointments.append(row["doc"])

    return appointments