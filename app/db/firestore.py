import firebase_admin
from firebase_admin import credentials, firestore

from app.core.config import settings

_app = None
_db = None


def get_firestore():
    global _app, _db

    if not firebase_admin._apps:
        cred = credentials.ApplicationDefault()
        _app = firebase_admin.initialize_app(cred)

    if _db is None:
        _db = firestore.client()

    return _db
