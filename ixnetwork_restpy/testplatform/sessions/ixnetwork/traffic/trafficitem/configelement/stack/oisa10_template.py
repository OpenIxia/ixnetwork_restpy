from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class Oisa10(Base):
    __slots__ = ()
    _SDM_NAME = "oisa10"
    _SDM_ATT_MAP = {
        "HeaderVersion": "oisa10.header.version-1",
        "HeaderVc": "oisa10.header.vc-2",
        "HeaderUdf1": "oisa10.header.udf1-3",
        "HeaderFormat": "oisa10.header.format-4",
        "HeaderPktType": "oisa10.header.pktType-5",
        "HeaderUdf2": "oisa10.header.udf2-6",
        "HeaderLength": "oisa10.header.length-7",
        "HeaderCompletionStatus": "oisa10.header.completionStatus-8",
        "HeaderUdf3": "oisa10.header.udf3-9",
        "HeaderTagID": "oisa10.header.tagID-10",
        "HeaderEntropy": "oisa10.header.entropy-11",
        "HeaderDestID": "oisa10.header.destID-12",
        "HeaderPackingNumber": "oisa10.header.packingNumber-13",
        "HeaderSrcID": "oisa10.header.srcID-14",
        "HeaderProtocolType": "oisa10.header.protocolType-15",
        "Udf16Udf15to0": "oisa10.header.udf4.udf16.udf15to0-16",
        "Udf3157Udf15to13": "oisa10.header.udf4.udf3157.udf15to13-17",
        "Udf3157Udf12": "oisa10.header.udf4.udf3157.udf12-18",
        "Udf3157Udf11to7": "oisa10.header.udf4.udf3157.udf11to7-19",
        "Udf3157Udf6to0": "oisa10.header.udf4.udf3157.udf6to0-20",
        "MemoryAddressHolderMemoryAddress": "oisa10.header.memoryAddressHolder.memoryAddress-21",
    }

    def __init__(self, parent, list_op=False):
        super(Oisa10, self).__init__(parent, list_op)

    @property
    def HeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderVersion"]))

    @property
    def HeaderVc(self):
        """
        Display Name: Virtual Channel
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderVc"]))

    @property
    def HeaderUdf1(self):
        """
        Display Name: UDF
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderUdf1"]))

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
        Display Name: Packet Type
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderPktType"]))

    @property
    def HeaderUdf2(self):
        """
        Display Name: UDF
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderUdf2"]))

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
    def HeaderCompletionStatus(self):
        """
        Display Name: Completion Status
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["HeaderCompletionStatus"])
        )

    @property
    def HeaderUdf3(self):
        """
        Display Name: UDF
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderUdf3"]))

    @property
    def HeaderTagID(self):
        """
        Display Name: Tag ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderTagID"]))

    @property
    def HeaderEntropy(self):
        """
        Display Name: Entropy
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderEntropy"]))

    @property
    def HeaderDestID(self):
        """
        Display Name: Destination ID
        Default Value: 0x0000
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderDestID"]))

    @property
    def HeaderPackingNumber(self):
        """
        Display Name: Packing Number
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["HeaderPackingNumber"])
        )

    @property
    def HeaderSrcID(self):
        """
        Display Name: Source ID
        Default Value: 0x0000
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["HeaderSrcID"]))

    @property
    def HeaderProtocolType(self):
        """
        Display Name: Protocol Type
        Default Value: 0x7777
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["HeaderProtocolType"])
        )

    @property
    def Udf16Udf15to0(self):
        """
        Display Name: UDF [15:0]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Udf16Udf15to0"]))

    @property
    def Udf3157Udf15to13(self):
        """
        Display Name: UDF [15:13]
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["Udf3157Udf15to13"])
        )

    @property
    def Udf3157Udf12(self):
        """
        Display Name: UDF [12]
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Udf3157Udf12"]))

    @property
    def Udf3157Udf11to7(self):
        """
        Display Name: UDF [11:7]
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["Udf3157Udf11to7"])
        )

    @property
    def Udf3157Udf6to0(self):
        """
        Display Name: UDF [6:0]
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["Udf3157Udf6to0"])
        )

    @property
    def MemoryAddressHolderMemoryAddress(self):
        """
        Display Name: Memory Address
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["MemoryAddressHolderMemoryAddress"]),
        )

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
