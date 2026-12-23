from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class EthLink(Base):
    __slots__ = ()
    _SDM_NAME = "ethLink"
    _SDM_ATT_MAP = {
        "HeaderDestGPUID": "ethLink.header.destGPUID-1",
        "HeaderEntropy": "ethLink.header.entropy-2",
        "HeaderReserved": "ethLink.header.reserved-3",
        "HeaderPackNum": "ethLink.header.packNum-4",
        "HeaderSourceGPUID": "ethLink.header.sourceGPUID-5",
        "HeaderMetaData": "ethLink.header.metaData-6",
        "HeaderFormat": "ethLink.header.format-7",
        "HeaderPktType": "ethLink.header.pktType-8",
        "HeaderLength": "ethLink.header.length-9",
        "HeaderEtherType": "ethLink.header.etherType-10",
        "HeaderRsv": "ethLink.header.rsv-11",
        "HeaderTtl": "ethLink.header.ttl-12",
        "HeaderDscp": "ethLink.header.dscp-13",
        "HeaderEcn": "ethLink.header.ecn-14",
    }

    def __init__(self, parent, list_op=False):
        super(EthLink, self).__init__(parent, list_op)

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
    def HeaderEntropy(self):
        """
        Display Name: Entropy
        Default Value: 0x0000
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderEntropy"]))

    @property
    def HeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["HeaderReserved"])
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
    def HeaderMetaData(self):
        """
        Display Name: MetaData
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["HeaderMetaData"])
        )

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
    def HeaderLength(self):
        """
        Display Name: Length
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderLength"]))

    @property
    def HeaderEtherType(self):
        """
        Display Name: EtherType
        Default Value: 0x5555
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["HeaderEtherType"])
        )

    @property
    def HeaderRsv(self):
        """
        Display Name: RSV
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderRsv"]))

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
