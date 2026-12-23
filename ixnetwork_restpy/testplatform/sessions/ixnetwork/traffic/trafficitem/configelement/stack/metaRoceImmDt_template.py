from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class MetaRoceImmDt(Base):
    __slots__ = ()
    _SDM_NAME = "metaRoceImmDt"
    _SDM_ATT_MAP = {
        "ImmDtImmediateData": "metaRoceImmDt.immDt.immediateData-1",
    }

    def __init__(self, parent, list_op=False):
        super(MetaRoceImmDt, self).__init__(parent, list_op)

    @property
    def ImmDtImmediateData(self):
        """
        Display Name: Immediate Data
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ImmDtImmediateData"])
        )

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
