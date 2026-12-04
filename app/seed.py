"""Command-line commands for setting up the database.

    flask --app app init-db   create empty tables (removes any existing data)
    flask --app app seed      recreate the tables and fill them with sample data

All sample data is synthetic: the people, emails and equipment are made up.
"""

import os
from datetime import date, datetime, time, timedelta

import click
from flask.cli import with_appcontext

from app.extensions import db
from app.models import Booking, Equipment, FaultReport, MaintenanceTask, User


def register_commands(app):
    app.cli.add_command(init_db_command)
    app.cli.add_command(seed_command)


@click.command("init-db")
@with_appcontext
def init_db_command():
    db.drop_all()
    db.create_all()
    click.echo("Database tables created (any old data was removed).")


@click.command("seed")
@with_appcontext
def seed_command():
    password = os.environ.get("SEED_PASSWORD")
    if not password:
        raise click.ClickException(
            "SEED_PASSWORD is not set. Add it to your .env file (see .env.example)."
        )

    db.drop_all()
    db.create_all()
    counts = seed_sample_data(password)

    click.echo("Sample data created:")
    for table, count in counts.items():
        click.echo(f"  {table}: {count}")
    click.echo("Sample users (all use SEED_PASSWORD from your .env):")
    for user in User.query.order_by(User.role, User.email):
        click.echo(f"  {user.role:<11} {user.email}")


def seed_sample_data(password):
    """Add synthetic users, equipment, bookings, faults and maintenance tasks.

    Dates are relative to today, so there is always an upcoming booking and an
    overdue maintenance task to test with. Returns how many rows were added.
    """
    today = date.today()

    def at(days_from_today, hour, minute=0):
        return datetime.combine(today + timedelta(days=days_from_today), time(hour, minute))

    # Users: one admin, two technicians, two academic staff
    users = {}
    for key, name, email, role in [
        ("admin", "Alex Morgan", "admin@lab.example", "admin"),
        ("tech1", "Sam Patel", "sam.patel@lab.example", "technician"),
        ("tech2", "Jordan Lee", "jordan.lee@lab.example", "technician"),
        ("staff1", "Dr Priya Shah", "priya.shah@lab.example", "staff"),
        ("staff2", "Dr Tom Fischer", "tom.fischer@lab.example", "staff"),
    ]:
        user = User(name=name, email=email, role=role)
        user.set_password(password)
        users[key] = user
    db.session.add_all(users.values())

    # Equipment across four labs
    equipment = {}
    for tag, name, description, location, status in [
        ("MIC-001", "Compound microscope", "Brightfield, 4x to 100x objectives",
         "Biology Lab 2.14", "available"),
        ("MIC-002", "Fluorescence microscope", "LED fluorescence, three filter sets",
         "Biology Lab 2.14", "under_maintenance"),
        ("INC-001", "CO2 incubator", "170 litre, 5% CO2",
         "Biology Lab 2.14", "available"),
        ("CEN-001", "Benchtop centrifuge", "Up to 15,000 rpm",
         "Chemistry Lab 1.02", "available"),
        ("SPEC-001", "UV-Vis spectrophotometer", "190 to 1100 nm",
         "Chemistry Lab 1.02", "booked"),
        ("BAL-001", "Analytical balance", "0.1 mg readability",
         "Chemistry Lab 1.02", "available"),
        ("OSC-001", "Digital oscilloscope", "4 channels, 200 MHz",
         "Physics Lab G.05", "available"),
        ("OSC-002", "Digital oscilloscope", "4 channels, 200 MHz",
         "Physics Lab G.05", "out_of_service"),
        ("PSU-001", "Bench power supply", "0 to 30 V, 0 to 5 A",
         "Physics Lab G.05", "available"),
        ("PRN-001", "3D printer", "FDM, 250 x 210 x 210 mm build volume",
         "Engineering Workshop", "available"),
    ]:
        equipment[tag] = Equipment(
            asset_tag=tag, name=name, description=description,
            location=location, status=status,
        )
    db.session.add_all(equipment.values())

    bookings = [
        Booking(equipment=equipment["SPEC-001"], user=users["staff1"],
                start_time=at(0, 10), end_time=at(0, 12), purpose="Absorbance practical"),
        Booking(equipment=equipment["MIC-001"], user=users["staff2"],
                start_time=at(1, 9), end_time=at(1, 11), purpose="Cell biology teaching"),
        Booking(equipment=equipment["OSC-001"], user=users["staff1"],
                start_time=at(2, 14), end_time=at(2, 16), purpose="Signals lab"),
        Booking(equipment=equipment["PRN-001"], user=users["staff2"],
                start_time=at(3, 13), end_time=at(3, 17), purpose="Prototype parts",
                status="cancelled"),
    ]
    db.session.add_all(bookings)

    faults = [
        FaultReport(equipment=equipment["OSC-002"], reported_by=users["staff2"],
                    title="No signal on channel 2",
                    description="Channel 2 shows a flat line with a known-good probe.",
                    severity="high", status="open"),
        FaultReport(equipment=equipment["MIC-002"], reported_by=users["staff1"],
                    title="Lamp flickering",
                    description="Fluorescence lamp flickers after about 10 minutes.",
                    severity="medium", status="in_progress"),
        FaultReport(equipment=equipment["CEN-001"], reported_by=users["staff1"],
                    title="Lid sensor error",
                    description="Error E3 on start-up; cleared after reseating the lid.",
                    severity="low", status="resolved", resolved_at=at(-2, 15)),
    ]
    db.session.add_all(faults)

    tasks = [
        MaintenanceTask(equipment=equipment["MIC-002"], technician=users["tech1"],
                        description="Replace fluorescence lamp",
                        due_date=today + timedelta(days=3), status="in_progress"),
        MaintenanceTask(equipment=equipment["CEN-001"], technician=users["tech2"],
                        description="Annual safety service",
                        due_date=today - timedelta(days=5), status="scheduled"),
        MaintenanceTask(equipment=equipment["INC-001"], technician=None,
                        description="Calibrate CO2 sensor",
                        due_date=today + timedelta(days=10), status="scheduled"),
        MaintenanceTask(equipment=equipment["BAL-001"], technician=users["tech1"],
                        description="Calibration check",
                        due_date=today - timedelta(days=20), status="completed",
                        completed_at=at(-21, 11)),
    ]
    db.session.add_all(tasks)

    db.session.commit()

    return {
        "users": len(users),
        "equipment": len(equipment),
        "bookings": len(bookings),
        "fault reports": len(faults),
        "maintenance tasks": len(tasks),
    }
