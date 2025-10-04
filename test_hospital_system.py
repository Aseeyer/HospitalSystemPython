import unittest
from datetime import datetime, timedelta
from Hospital_System import Person, Doctor, Patient, Appointment, QueueManager, HospitalSystem


class TestHospitalSystem(unittest.TestCase):

    def setUp(self):
        self.hospital_system = HospitalSystem()
        self.doctor_1 = Doctor(1, "Dr. Michael Smith", "09012345678", "Cardiology")
        self.doctor_2 = Doctor(2, "Dr. Jane Doe", "08098765432", "Neurology")
        self.patient_1 = Patient(1, "John Doe", "09011112222", 35, "Headache")
        self.patient_2 = Patient(2, "Mary Johnson", "07033334444", 42, "Chest pain")

    def test_that_person_details_are_returned_correctly(self):
        person = Person(1, "John Doe", "09012345678")
        self.assertEqual(person.get_details(), "John Doe (09012345678)")

    def test_that_doctor_can_set_and_check_availability(self):
        self.doctor_1.set_availability(False)
        self.assertFalse(self.doctor_1.is_available())
        self.doctor_1.set_availability(True)
        self.assertTrue(self.doctor_1.is_available())

    def test_that_patient_can_update_reason_for_visit(self):
        self.patient_1.update_reason_for_visit("Fever")
        self.assertEqual(self.patient_1.reason_for_visit, "Fever")

    def test_that_appointment_can_be_scheduled_and_have_correct_status(self):
        appointment_datetime = datetime.now()
        appointment = Appointment(1, self.doctor_1, self.patient_1, appointment_datetime)
        appointment.schedule()
        self.assertEqual(appointment.status, "scheduled")

    def test_that_appointment_can_be_cancelled(self):
        appointment = Appointment(1, self.doctor_1, self.patient_1, datetime.now())
        appointment.cancel()
        self.assertEqual(appointment.status, "cancelled")

    def test_that_appointment_can_be_rescheduled(self):
        appointment = Appointment(1, self.doctor_1, self.patient_1, datetime.now())
        new_datetime = datetime.now() + timedelta(days=1)
        appointment.reschedule(new_datetime)
        self.assertEqual(appointment.status, "rescheduled")
        self.assertEqual(appointment.appointment_datetime, new_datetime)

    def test_that_patient_can_be_added_and_called_from_queue(self):
        queue = QueueManager()
        queue.add_patient_to_queue(self.patient_1)
        queue.add_patient_to_queue(self.patient_2)
        first_called = queue.call_next_patient()
        self.assertEqual(first_called.full_name, "John Doe")
        self.assertEqual(len(queue.waiting_queue), 1)

    def test_that_emergency_patient_is_prioritized(self):
        queue = QueueManager()
        queue.add_patient_to_queue(self.patient_1)
        queue.prioritize_emergency_patient(self.patient_2)
        next_patient = queue.call_next_patient()
        self.assertEqual(next_patient.full_name, "Mary Johnson")

    def test_that_doctor_and_patient_can_be_registered(self):
        self.hospital_system.register_doctor(self.doctor_1)
        self.hospital_system.register_patient(self.patient_1)
        self.assertIn(self.doctor_1, self.hospital_system.doctors)
        self.assertIn(self.patient_1, self.hospital_system.patients)

    def test_that_appointment_can_be_scheduled_for_available_doctor(self):
        appointment_datetime = datetime.now()
        self.hospital_system.register_doctor(self.doctor_1)
        self.hospital_system.register_patient(self.patient_1)
        appointment = self.hospital_system.schedule_appointment(self.doctor_1, self.patient_1, appointment_datetime)
        self.assertIsNotNone(appointment)
        self.assertEqual(len(self.hospital_system.appointments), 1)

    def test_that_appointment_cannot_be_scheduled_if_doctor_unavailable(self):
        self.doctor_1.set_availability(False)
        appointment_datetime = datetime.now()
        appointment = self.hospital_system.schedule_appointment(self.doctor_1, self.patient_1, appointment_datetime)
        self.assertIsNone(appointment)

    def test_that_duplicate_appointment_cannot_be_scheduled_for_same_doctor_and_time(self):
        self.hospital_system.register_doctor(self.doctor_1)
        self.hospital_system.register_patient(self.patient_1)
        appointment_datetime = datetime.now()
        self.hospital_system.schedule_appointment(self.doctor_1, self.patient_1, appointment_datetime)
        duplicate_appointment = self.hospital_system.schedule_appointment(self.doctor_1, self.patient_2, appointment_datetime)
        self.assertIsNone(duplicate_appointment)

    def test_that_hospital_insights_are_correctly_generated(self):
        self.hospital_system.register_doctor(self.doctor_1)
        self.hospital_system.register_patient(self.patient_1)
        self.hospital_system.queue_manager.add_patient_to_queue(self.patient_1)
        self.hospital_system.schedule_appointment(self.doctor_1, self.patient_1, datetime.now())
        insights = self.hospital_system.get_hospital_insights()
        expected = {
            "total_doctors": 1,
            "total_patients": 1,
            "total_appointments": 1,
            "queue_length": 1,
        }
        self.assertEqual(insights, expected)


if __name__ == "__main__":
    unittest.main()
