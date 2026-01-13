from datetime import datetime
from app.db.firestore import get_firestore


class UserRepository:
    def __init__(self):
        self.db = get_firestore()
        self.collection = self.db.collection("users")

    def get_by_email(self, email: str):
        query = self.collection.where("email", "==", email).limit(1).stream()
        for doc in query:
            return {"id": doc.id, **doc.to_dict()}
        return None

    def create(self, email: str, hashed_password: str):
        doc_ref = self.collection.document()
        data = {
            "email": email,
            "hashed_password": hashed_password,
            "is_active": True,
            "created_at": datetime.utcnow(),
        }
        doc_ref.set(data)
        return {"id": doc_ref.id, **data}
    
    def get_by_id(self, user_id: str):
        doc = self.collection.document(user_id).get()
        if not doc.exists:
            return None
        return {"id": doc.id, **doc.to_dict()}
