from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class MetaRoceAtomicEth(Base):
    __slots__ = ()
    _SDM_NAME = "metaRoceAtomicEth"
    _SDM_ATT_MAP = {
        "AtomicEthVirtualAddress": "metaRoceAtomicEth.atomicEth.virtualAddress-1",
        "AtomicEthRKey": "metaRoceAtomicEth.atomicEth.rKey-2",
        "AtomicEthSwapOrAddData": "metaRoceAtomicEth.atomicEth.swapOrAddData-3",
        "AtomicEthCompareData": "metaRoceAtomicEth.atomicEth.compareData-4",
    }

    def __init__(self, parent, list_op=False):
        super(MetaRoceAtomicEth, self).__init__(parent, list_op)

    @property
    def AtomicEthVirtualAddress(self):
        """
        Display Name: Virtual Address
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicEthVirtualAddress"])
        )

    @property
    def AtomicEthRKey(self):
        """
        Display Name: R Key
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["AtomicEthRKey"]))

    @property
    def AtomicEthSwapOrAddData(self):
        """
        Display Name: Swap or Add Data
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicEthSwapOrAddData"])
        )

    @property
    def AtomicEthCompareData(self):
        """
        Display Name: Compare Data
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicEthCompareData"])
        )

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
