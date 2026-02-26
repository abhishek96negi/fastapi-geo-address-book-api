import math
from sqlalchemy.orm import Session
from src.models.address import Address
from src.schemas.address import AddressCreate, AddressUpdate
from src.repositories.address_repository import AddressRepository
from src.core.exceptions import NotFoundException

address_repo = AddressRepository()

def haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the great circle distance between two points
    on the earth (specified in decimal degrees)
    Returns distance in kilometers.
    """
    R = 6371.0  # Earth radius in kilometers

    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)

    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad

    a = math.sin(dlat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    distance = R * c
    return distance

class AddressService:
    def create_address(self, db: Session, address: AddressCreate):
        return address_repo.create_address(db=db, address=address)

    def get_address(self, db: Session, address_id: int):
        address = address_repo.get_address(db=db, address_id=address_id)
        if not address:
            raise NotFoundException(detail="Address not found")
        return address

    def get_addresses(self, db: Session, skip: int = 0, limit: int = 100):
        return address_repo.get_addresses(db=db, skip=skip, limit=limit)

    def update_address(self, db: Session, address_id: int, address_update: AddressUpdate):
        db_address = self.get_address(db=db, address_id=address_id)
        return address_repo.update_address(db=db, db_address=db_address, address_update=address_update)

    def delete_address(self, db: Session, address_id: int):
        db_address = self.get_address(db=db, address_id=address_id)
        address_repo.delete_address(db=db, db_address=db_address)

    def get_nearby_addresses(self, db: Session, lat: float, lon: float, distance_km: float):
        """
        Retrieves all addresses within a given distance_km of coordinates (lat, lon).
        It fetches all addresses and calculates distance in Python.
        For a large scale application, spatial indexing in database (like PostGIS) would be preferred.
        """
        all_addresses = address_repo.get_addresses(db=db, skip=0, limit=100000)
        nearby_addresses = []
        for address in all_addresses:
            dist = haversine(lat, lon, address.latitude, address.longitude)
            if dist <= distance_km:
                nearby_addresses.append({
                    "address": address,
                    "distance_km": dist
                })
        
        # Sort by distance
        nearby_addresses.sort(key=lambda x: x["distance_km"])
        return nearby_addresses
