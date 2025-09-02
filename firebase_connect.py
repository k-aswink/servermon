import firebase_admin
from firebase_admin import credentials, db
from collect import top_processes
from collect import resource

# Path to your downloaded service account key
cred = credentials.Certificate("example.json")

# Initialize the app with the service account and DB URL
firebase_admin.initialize_app(cred, {
    'databaseURL': 'db'  # Replace with your DB URL
})

# Reference to the database path
ref = db.reference('server_ashx')

# Your Python output data'

while True:
    cpu,mem,swap = resource()
    x_procs = top_processes()


    print(cpu,mem,swap)
    print(x_procs)
    print("Data upload to firebase realtim DB successful")

    data = {
        'cpu': cpu,
        'memory': mem,
        'swap': swap,
        'procs': x_procs
    }

    # Upload data
    ref.set(data)
