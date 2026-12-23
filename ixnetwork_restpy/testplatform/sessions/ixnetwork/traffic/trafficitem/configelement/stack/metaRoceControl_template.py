from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class MetaRoceControl(Base):
    __slots__ = ()
    _SDM_NAME = "metaRoceControl"
    _SDM_ATT_MAP = {
        "ControlControlType": "metaRoceControl.control.controlType-1",
        "ControlResponseIdentifier": "metaRoceControl.control.responseIdentifier-2",
        "ControlControlTimestamp": "metaRoceControl.control.controlTimestamp-3",
    }

    def __init__(self, parent, list_op=False):
        super(MetaRoceControl, self).__init__(parent, list_op)

    @property
    def ControlControlType(self):
        """
        Display Name: Control Type
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ControlControlType"])
        )

    @property
    def ControlResponseIdentifier(self):
        """
        Display Name: Response Identifier
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ControlResponseIdentifier"])
        )

    @property
    def ControlControlTimestamp(self):
        """
        Display Name: Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ControlControlTimestamp"])
        )

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
