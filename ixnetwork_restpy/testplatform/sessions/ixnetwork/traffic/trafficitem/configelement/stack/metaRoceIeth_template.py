from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class MetaRoceIeth(Base):
    __slots__ = ()
    _SDM_NAME = "metaRoceIeth"
    _SDM_ATT_MAP = {
        "IethRKey": "metaRoceIeth.ieth.rKey-1",
    }

    def __init__(self, parent, list_op=False):
        super(MetaRoceIeth, self).__init__(parent, list_op)

    @property
    def IethRKey(self):
        """
        Display Name: R Key to Invalidate
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["IethRKey"]))

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
