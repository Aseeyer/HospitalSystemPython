from datetime import datetime


class Person:
    def __init__(self, person_id, full_name, contact_information):
        self.id = person_id
        self.full_name = full_name
        self.contact_information = contact_information

    def get_details(self):
        return f"{self.full_name} ({self.contact_information})"


class Doctor(Person):
    def __init__(self, person_id, full_name, contact_information, department):
        super().__init__(person_id, full_name, contact_information)
        self.department = department
        self.available = True

    def set_availability(self, is_available):
        self.available = is_available

    def is_available(self):
        return self.available


class Patient(Person):
    def __init__(self, person_id, full_name, contact_information, age, reason_for_visit):
        super().__init__(person_id, full_name, contact_information)
        self.age = age
        self.reason_for_visit = reason_for_visit

    def update_reason_for_visit(self, new_reason):
        self.reason_for_visit = new_reason


class Appointment:
    def __init__(self, appointment_id, doctor, patient, appointment_datetime):
        self.appointment_id = appointment_id
        self.doctor = doctor
        self.patient = patient
        self.appointment_datetime = appointment_datetime
        self.status = "scheduled"

    def schedule(self):
        self.status = "scheduled"

    def cancel(self):
        self.status = "cancelled"

    def reschedule(self, new_datetime):
        self.appointment_datetime = new_datetime
        self.status = "rescheduled"


class QueueManager:
    def __init__(self):
        self.waiting_queue = []

    def add_patient_to_queue(self, patient):
        self.waiting_queue.append(patient)

    def call_next_patient(self):
        if self.waiting_queue:
            return self.waiting_queue.pop(0)
        return None

    def prioritize_emergency_patient(self, patient):
        self.waiting_queue.insert(0, patient)

    def mark_patient_status(self, patient, status):
        patient.status = status


class HospitalSystem:
    def __init__(self):
        self.doctors = []
        self.patients = []
        self.appointments = []
        self.queue_manager = QueueManager()

    def register_doctor(self, doctor):
        self.doctors.append(doctor)

    def register_patient(self, patient):
        self.patients.append(patient)

    def schedule_appointment(self, doctor, patient, appointment_datetime):
        if not doctor.is_available():
            return None

        for existing_appointment in self.appointments:
            if (
                existing_appointment.doctor.id == doctor.id
                and existing_appointment.appointment_datetime == appointment_datetime
            ):
                return None

        appointment = Appointment(
            len(self.appointments) + 1, doctor, patient, appointment_datetime
        )
        self.appointments.append(appointment)
        return appointment

    def view_all_doctors(self):
        return self.doctors

    def view_all_appointments(self):
        return self.appointments

    def get_hospital_insights(self):
        return {
            "total_doctors": len(self.doctors),
            "total_patients": len(self.patients),
            "total_appointments": len(self.appointments),
            "queue_length": len(self.queue_manager.waiting_queue),
        }
