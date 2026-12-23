from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class MetaRoceReth(Base):
    __slots__ = ()
    _SDM_NAME = "metaRoceReth"
    _SDM_ATT_MAP = {
        "RethMessageAddress": "metaRoceReth.reth.messageAddress-1",
        "RethRKey": "metaRoceReth.reth.rKey-2",
        "RethMessageLength": "metaRoceReth.reth.messageLength-3",
    }

    def __init__(self, parent, list_op=False):
        super(MetaRoceReth, self).__init__(parent, list_op)

    @property
    def RethMessageAddress(self):
        """
        Display Name: Message Address
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RethMessageAddress"])
        )

    @property
    def RethRKey(self):
        """
        Display Name: R Key
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["RethRKey"]))

    @property
    def RethMessageLength(self):
        """
        Display Name: Message Length
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RethMessageLength"])
        )

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
