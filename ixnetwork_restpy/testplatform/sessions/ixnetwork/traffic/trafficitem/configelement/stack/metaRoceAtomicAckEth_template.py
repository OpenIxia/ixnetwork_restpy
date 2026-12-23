from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class MetaRoceAtomicAckEth(Base):
    __slots__ = ()
    _SDM_NAME = "metaRoceAtomicAckEth"
    _SDM_ATT_MAP = {
        "AtomicAckEthOriginalRemoteData": "metaRoceAtomicAckEth.atomicAckEth.originalRemoteData-1",
    }

    def __init__(self, parent, list_op=False):
        super(MetaRoceAtomicAckEth, self).__init__(parent, list_op)

    @property
    def AtomicAckEthOriginalRemoteData(self):
        """
        Display Name: Original Remote Data
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["AtomicAckEthOriginalRemoteData"]),
        )

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
