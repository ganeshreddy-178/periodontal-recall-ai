"""Patient Portal endpoints — patients log in and view their own results."""
from flask import Blueprint
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import db
from ..models.user import User
from ..models.patient import Patient
from ..models.prediction import Prediction
from ..models.reminder import RecallReminder
from ..utils.responses import success, error
from ..utils.rbac import role_required

portal_bp = Blueprint("portal", __name__)


def _get_patient_record(uid: int):
    """Return the Patient linked to this portal user, or None."""
    return Patient.query.filter_by(account_user_id=uid, is_active=True).first()


@portal_bp.get("/me")
@role_required("patient")
def portal_me():
    """Return the patient's own profile + latest recall info."""
    uid     = int(get_jwt_identity())
    patient = _get_patient_record(uid)
    if not patient:
        return error("No patient record linked to this account. Contact your dentist.", 404)

    # Latest prediction
    latest_pred = (Prediction.query
                   .filter_by(patient_id=patient.id)
                   .order_by(Prediction.created_at.desc())
                   .first())

    # Next upcoming reminder
    next_reminder = (RecallReminder.query
                     .filter_by(patient_id=patient.id, status="pending")
                     .order_by(RecallReminder.due_date.asc())
                     .first())

    return success({
        "patient":        patient.to_dict(),
        "latest_result":  latest_pred.to_dict()   if latest_pred   else None,
        "next_recall":    next_reminder.to_dict()  if next_reminder else None,
    })


@portal_bp.get("/results")
@role_required("patient")
def portal_results():
    """Return all prediction results for this patient (newest first)."""
    uid     = int(get_jwt_identity())
    patient = _get_patient_record(uid)
    if not patient:
        return error("No patient record linked to this account. Contact your dentist.", 404)

    predictions = (Prediction.query
                   .filter_by(patient_id=patient.id)
                   .order_by(Prediction.created_at.desc())
                   .all())
    return success({
        "patient":     patient.to_dict(),
        "results":     [p.to_dict() for p in predictions],
        "total":       len(predictions),
    })


@portal_bp.get("/reminders")
@role_required("patient")
def portal_reminders():
    """Return all recall reminders for this patient."""
    uid     = int(get_jwt_identity())
    patient = _get_patient_record(uid)
    if not patient:
        return error("No patient record linked to this account. Contact your dentist.", 404)

    reminders = (RecallReminder.query
                 .filter_by(patient_id=patient.id)
                 .order_by(RecallReminder.due_date.asc())
                 .all())
    return success({
        "reminders": [r.to_dict() for r in reminders],
        "total":     len(reminders),
    })
