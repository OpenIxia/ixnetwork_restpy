from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class EthX(Base):
    __slots__ = ()
    _SDM_NAME = "ethX"
    _SDM_ATT_MAP = {
        "HeaderDestGPUID": "ethX.header.destGPUID-1",
        "HeaderReserved1": "ethX.header.reserved1-2",
        "HeaderSourceGPUID": "ethX.header.sourceGPUID-3",
        "HeaderReserved2": "ethX.header.Reserved2-4",
        "HeaderPackNum": "ethX.header.packNum-5",
        "HeaderFormat": "ethX.header.format-6",
        "HeaderPktType": "ethX.header.pktType-7",
        "HeaderEtherType": "ethX.header.etherType-8",
        "HeaderRsv2": "ethX.header.rsv2-9",
        "HeaderTtl": "ethX.header.ttl-10",
        "HeaderDscp": "ethX.header.dscp-11",
        "HeaderEcn": "ethX.header.ecn-12",
    }

    def __init__(self, parent, list_op=False):
        super(EthX, self).__init__(parent, list_op)

    @property
    def HeaderDestGPUID(self):
        """
        Display Name: Dest GPU ID
        Default Value: 0x0000
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["HeaderDestGPUID"])
        )

    @property
    def HeaderReserved1(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["HeaderReserved1"])
        )

    @property
    def HeaderSourceGPUID(self):
        """
        Display Name: Source GPU ID
        Default Value: 0x0000
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["HeaderSourceGPUID"])
        )

    @property
    def HeaderReserved2(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["HeaderReserved2"])
        )

    @property
    def HeaderPackNum(self):
        """
        Display Name: PackNum
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderPackNum"]))

    @property
    def HeaderFormat(self):
        """
        Display Name: Format
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderFormat"]))

    @property
    def HeaderPktType(self):
        """
        Display Name: PktType
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderPktType"]))

    @property
    def HeaderEtherType(self):
        """
        Display Name: EtherType
        Default Value: 0x6666
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["HeaderEtherType"])
        )

    @property
    def HeaderRsv2(self):
        """
        Display Name: RSV
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderRsv2"]))

    @property
    def HeaderTtl(self):
        """
        Display Name: TTL
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderTtl"]))

    @property
    def HeaderDscp(self):
        """
        Display Name: DSCP
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderDscp"]))

    @property
    def HeaderEcn(self):
        """
        Display Name: ECN
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderEcn"]))

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
