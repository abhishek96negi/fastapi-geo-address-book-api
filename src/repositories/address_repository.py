from sqlalchemy.orm import Session
from src.models.address import Address
from src.schemas.address import AddressCreate, AddressUpdate

class AddressRepository:
    def get_address(self, db: Session, address_id: int):
        return db.query(Address).filter(Address.id == address_id).first()

    def get_addresses(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(Address).offset(skip).limit(limit).all()

    def create_address(self, db: Session, address: AddressCreate):
        db_address = Address(
            name=address.name,
            latitude=address.latitude,
            longitude=address.longitude
        )
        db.add(db_address)
        db.commit()
        db.refresh(db_address)
        return db_address

    def update_address(self, db: Session, db_address: Address, address_update: AddressUpdate):
        update_data = address_update.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_address, key, value)
        
        db.commit()
        db.refresh(db_address)
        return db_address

    def delete_address(self, db: Session, db_address: Address):
        db.delete(db_address)
        db.commit()
