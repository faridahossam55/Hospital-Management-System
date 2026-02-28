import os
from datetime import datetime


# =========================
#        Patient Class
# =========================
class Patient:
    def __init__(self, patient_id, name, age, gender, disease):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.disease = disease
        self.visit_history = []

    def update_details(self, name=None, age=None, gender=None, disease=None):
        if name:
            self.name = name
        if age:
            self.age = age
        if gender:
            self.gender = gender
        if disease:
            self.disease = disease


# =========================
#        Doctor Class
# =========================
class Doctor:
    def __init__(self, doctor_id, name, age, gender, specialty):
        self.doctor_id = doctor_id
        self.name = name
        self.age = age
        self.gender = gender
        self.specialty = specialty
        self.availability = []   # list of booked dates


# =========================
#      Appointment Class
# =========================
class Appointment:
    def __init__(self, appointment_id, patient_id, doctor_id, appointment_date):
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.appointment_date = appointment_date


# =========================
#      HospitalSystem
# =========================
class HospitalSystem:
    def __init__(self):
        self.patients = {}
        self.doctors = {}
        self.appointments = {}

        self.load_data()

    # ---------------------
    # Load Data
    # ---------------------
    def load_data(self):
        try:
            if os.path.exists("patients.txt"):
                with open("patients.txt", "r") as file:
                    for line in file:
                        data = line.strip().split("|")
                        patient = Patient(*data)
                        self.patients[patient.patient_id] = patient

            if os.path.exists("doctors.txt"):
                with open("doctors.txt", "r") as file:
                    for line in file:
                        data = line.strip().split("|")
                        doctor = Doctor(*data)
                        self.doctors[doctor.doctor_id] = doctor

            if os.path.exists("appointments.txt"):
                with open("appointments.txt", "r") as file:
                    for line in file:
                        data = line.strip().split("|")
                        appointment = Appointment(*data)
                        self.appointments[appointment.appointment_id] = appointment

        except Exception as e:
            print("Error loading data:", e)

    # ---------------------
    # Save Data
    # ---------------------
    def save_data(self):
        try:
            with open("patients.txt", "w") as file:
                for p in self.patients.values():
                    file.write(f"{p.patient_id}|{p.name}|{p.age}|{p.gender}|{p.disease}\n")

            with open("doctors.txt", "w") as file:
                for d in self.doctors.values():
                    file.write(f"{d.doctor_id}|{d.name}|{d.age}|{d.gender}|{d.specialty}\n")

            with open("appointments.txt", "w") as file:
                for a in self.appointments.values():
                    file.write(f"{a.appointment_id}|{a.patient_id}|{a.doctor_id}|{a.appointment_date}\n")

        except Exception as e:
            print("Error saving data:", e)

    # ---------------------
    # Add Patient
    # ---------------------
    def add_patient(self):
        try:
            patient_id = input("Enter Patient ID: ")
            if patient_id in self.patients:
                raise ValueError("Patient ID already exists!")

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            gender = input("Enter Gender: ")
            disease = input("Enter Disease: ")

            self.patients[patient_id] = Patient(patient_id, name, age, gender, disease)
            print("Patient added successfully!")

        except ValueError as e:
            print("Error:", e)

    # ---------------------
    # Add Doctor
    # ---------------------
    def add_doctor(self):
        try:
            doctor_id = input("Enter Doctor ID: ")
            if doctor_id in self.doctors:
                raise ValueError("Doctor ID already exists!")

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            gender = input("Enter Gender: ")
            specialty = input("Enter Specialty: ")

            self.doctors[doctor_id] = Doctor(doctor_id, name, age, gender, specialty)
            print("Doctor added successfully!")

        except ValueError as e:
            print("Error:", e)

    # ---------------------
    # Create Appointment
    # ---------------------
    def create_appointment(self):
        try:
            appointment_id = input("Enter Appointment ID: ")
            if appointment_id in self.appointments:
                raise ValueError("Appointment ID already exists!")

            patient_id = input("Enter Patient ID: ")
            if patient_id not in self.patients:
                raise ValueError("Patient does not exist!")

            doctor_id = input("Enter Doctor ID: ")
            if doctor_id not in self.doctors:
                raise ValueError("Doctor does not exist!")

            date_input = input("Enter Date (YYYY-MM-DD): ")
            appointment_date = datetime.strptime(date_input, "%Y-%m-%d")

            doctor = self.doctors[doctor_id]

            if date_input in doctor.availability:
                raise ValueError("Doctor not available on this date!")

            doctor.availability.append(date_input)

            self.appointments[appointment_id] = Appointment(
                appointment_id, patient_id, doctor_id, date_input
            )

            print("Appointment created successfully!")

        except ValueError as e:
            print("Error:", e)
        except Exception:
            print("Invalid date format! Use YYYY-MM-DD")
    
    # ---------------------
    # View All Patients
    # ---------------------
    def view_all_patients(self):
        if not self.patients:
            print("No patients found.")
            return

        print("\n--- Patients List ---")
        for p in self.patients.values():
            print(f"ID: {p.patient_id} | Name: {p.name} | Age: {p.age} | Gender: {p.gender} | Disease: {p.disease}")

    # ---------------------
    # View All Doctors
    # ---------------------
    def view_all_doctors(self):
        if not self.doctors:
            print("No doctors found.")
            return

        print("\n--- Doctors List ---")
        for d in self.doctors.values():
            print(f"ID: {d.doctor_id} | Name: {d.name} | Age: {d.age} | Gender: {d.gender} | Specialty: {d.specialty}")

    # ---------------------
    # View All Appointments
    # ---------------------
    def view_all_appointments(self):
        if not self.appointments:
            print("No appointments found.")
            return

        print("\n--- Appointments List ---")
        for a in self.appointments.values():
            patient = self.patients.get(a.patient_id)
            doctor = self.doctors.get(a.doctor_id)

            print(f"Appointment ID: {a.appointment_id}")
            print(f"Patient: {patient.name if patient else 'Unknown'} (ID: {a.patient_id})")
            print(f"Doctor: {doctor.name if doctor else 'Unknown'} (ID: {a.doctor_id})")
            print(f"Date: {a.appointment_date}")
            print("-" * 40)


    # ---------------------
    # Delete Patient
    # ---------------------
    def delete_patient(self):
        try:
            patient_id = input("Enter Patient ID to delete: ")

            if patient_id not in self.patients:
                raise ValueError("Patient not found!")

            # Check if patient has appointments
            for a in self.appointments.values():
                if a.patient_id == patient_id:
                    raise ValueError("Cannot delete patient with existing appointments!")

            del self.patients[patient_id]
            print("Patient deleted successfully!")

        except ValueError as e:
            print("Error:", e)

    # ---------------------
    # Delete Doctor
    # ---------------------
    def delete_doctor(self):
        try:
            doctor_id = input("Enter Doctor ID to delete: ")

            if doctor_id not in self.doctors:
                raise ValueError("Doctor not found!")

            # Check if doctor has appointments
            for a in self.appointments.values():
                if a.doctor_id == doctor_id:
                    raise ValueError("Cannot delete doctor with existing appointments!")

            del self.doctors[doctor_id]
            print("Doctor deleted successfully!")

        except ValueError as e:
            print("Error:", e)
    

    # ---------------------
    # Cancel Appointment
    # ---------------------
    def cancel_appointment(self):
        try:
            appointment_id = input("Enter Appointment ID to cancel: ")

            if appointment_id not in self.appointments:
                raise ValueError("Appointment not found!")

            appointment = self.appointments[appointment_id]

            doctor = self.doctors.get(appointment.doctor_id)

            # Remove date from doctor's availability
            if doctor and appointment.appointment_date in doctor.availability:
                doctor.availability.remove(appointment.appointment_date)

            del self.appointments[appointment_id]

            print("Appointment cancelled successfully!")

        except ValueError as e:
            print("Error:", e)
    def menu(self):
        while True:
            print("\n===== Hospital Management System =====")
            print("1. Add Patient")
            print("2. Add Doctor")
            print("3. Create Appointment")
            print("4. View All Patients")
            print("5. View All Doctors")
            print("6. View All Appointments")
            print("7. Delete Patient")
            print("8. Delete Doctor")
            print("9. Cancel Appointment")
            print("10. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.add_patient()
            elif choice == "2":
                self.add_doctor()
            elif choice == "3":
                self.create_appointment()
            elif choice == "4":
                self.view_all_patients()
            elif choice == "5":
                self.view_all_doctors()
            elif choice == "6":
                self.view_all_appointments()
            elif choice == "7":
                self.delete_patient()
            elif choice == "8":
                self.delete_doctor()
            elif choice == "9":
                self.cancel_appointment()
            elif choice == "10":
                self.save_data()
                print("Data saved. Exiting system...")
                break
            else:
                print("Invalid choice!")

# =========================
# Run System
# =========================
if __name__ == "__main__":
    system = HospitalSystem()
    system.menu()