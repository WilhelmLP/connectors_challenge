"""
Data validation logic for nuclear outage records.
"""

from typing import Dict, Any


class OutageValidator:
    """
    Validates required fields for nuclear outage records.
    """

    REQUIRED_FIELDS = {
        "period",
        "facility",
        "facilityName",
        "generator",
    }

    OPTIONAL_FIELDS = {
        "capacity",
        "outage",
        "percentOutage",
    }

    @classmethod
    def validate(cls, record: Dict[str, Any]) -> bool:
        """
        Validate a single outage record.

        Args:
            record (dict): Outage record.

        Returns:
            bool: True if valid, False otherwise.
        """
        # Campos mínimos obligatorios
        if not cls.REQUIRED_FIELDS.issubset(record.keys()):
            return False

        # Campos obligatorios no vacíos
        for field in cls.REQUIRED_FIELDS:
            if record[field] in (None, ""):
                return False

        return True
