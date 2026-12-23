from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class MetaRoceSaeth(Base):
    __slots__ = ()
    _SDM_NAME = "metaRoceSaeth"
    _SDM_ATT_MAP = {
        "SaethReserved": "metaRoceSaeth.saeth.reserved-1",
        "SaethCnp": "metaRoceSaeth.saeth.cnp-2",
        "SaethTag": "metaRoceSaeth.saeth.tag-3",
        "SaethCumulativeFsn": "metaRoceSaeth.saeth.cumulativeFsn-4",
        "SaethMaxFsn": "metaRoceSaeth.saeth.maxFsn-5",
        "SaethAckStatusType": "metaRoceSaeth.saeth.ackStatusType-6",
        "SaethAckStatusDetail": "metaRoceSaeth.saeth.ackStatusDetail-7",
        "SaethReserved": "metaRoceSaeth.saeth.reserved-8",
        "SaethCdmsn": "metaRoceSaeth.saeth.cdmsn-9",
        "SaethActivePortSet": "metaRoceSaeth.saeth.activePortSet-10",
        "SaethReserved": "metaRoceSaeth.saeth.reserved-11",
        "SaethRateHints": "metaRoceSaeth.saeth.rateHints-12",
        "SaethEchoTimestamp": "metaRoceSaeth.saeth.echoTimestamp-13",
        "FsnBitVectorFsnBitVector0": "metaRoceSaeth.saeth.fsnBitVector.fsnBitVector0-14",
        "FsnBitVectorFsnBitVector1": "metaRoceSaeth.saeth.fsnBitVector.fsnBitVector1-15",
        "FsnBitVectorFsnBitVector2": "metaRoceSaeth.saeth.fsnBitVector.fsnBitVector2-16",
        "FsnBitVectorFsnBitVector3": "metaRoceSaeth.saeth.fsnBitVector.fsnBitVector3-17",
        "FsnBitVectorFsnBitVector4": "metaRoceSaeth.saeth.fsnBitVector.fsnBitVector4-18",
        "FsnBitVectorFsnBitVector5": "metaRoceSaeth.saeth.fsnBitVector.fsnBitVector5-19",
        "FsnBitVectorFsnBitVector6": "metaRoceSaeth.saeth.fsnBitVector.fsnBitVector6-20",
        "FsnBitVectorFsnBitVector7": "metaRoceSaeth.saeth.fsnBitVector.fsnBitVector7-21",
        "RnrBitVectorRnrBitVector0": "metaRoceSaeth.saeth.rnrBitVector.rnrBitVector0-22",
        "RnrBitVectorRnrBitVector1": "metaRoceSaeth.saeth.rnrBitVector.rnrBitVector1-23",
        "RnrBitVectorRnrBitVector2": "metaRoceSaeth.saeth.rnrBitVector.rnrBitVector2-24",
        "RnrBitVectorRnrBitVector3": "metaRoceSaeth.saeth.rnrBitVector.rnrBitVector3-25",
        "RnrBitVectorRnrBitVector4": "metaRoceSaeth.saeth.rnrBitVector.rnrBitVector4-26",
        "RnrBitVectorRnrBitVector5": "metaRoceSaeth.saeth.rnrBitVector.rnrBitVector5-27",
        "RnrBitVectorRnrBitVector6": "metaRoceSaeth.saeth.rnrBitVector.rnrBitVector6-28",
        "RnrBitVectorRnrBitVector7": "metaRoceSaeth.saeth.rnrBitVector.rnrBitVector7-29",
    }

    def __init__(self, parent, list_op=False):
        super(MetaRoceSaeth, self).__init__(parent, list_op)

    @property
    def SaethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaethReserved"]))

    @property
    def SaethCnp(self):
        """
        Display Name: CNP: CE Count
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaethCnp"]))

    @property
    def SaethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaethTag"]))

    @property
    def SaethCumulativeFsn(self):
        """
        Display Name: Cumulative FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SaethCumulativeFsn"])
        )

    @property
    def SaethMaxFsn(self):
        """
        Display Name: Max FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaethMaxFsn"]))

    @property
    def SaethAckStatusType(self):
        """
        Display Name: Ack Status Type
        Default Value: 0
        Value Format: decimal
        Available enum values: ACK / SACK (000), 0, HRNR-NAK (001), 1, BRNR-NAK (010), 2, Error NAK (011), 3
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SaethAckStatusType"])
        )

    @property
    def SaethAckStatusDetail(self):
        """
        Display Name: Ack Status Detail / Backoff
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SaethAckStatusDetail"])
        )

    @property
    def SaethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaethReserved"]))

    @property
    def SaethCdmsn(self):
        """
        Display Name: CDMSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaethCdmsn"]))

    @property
    def SaethActivePortSet(self):
        """
        Display Name: Active Port Set
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SaethActivePortSet"])
        )

    @property
    def SaethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaethReserved"]))

    @property
    def SaethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SaethRateHints"])
        )

    @property
    def SaethEchoTimestamp(self):
        """
        Display Name: Echo Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SaethEchoTimestamp"])
        )

    @property
    def FsnBitVectorFsnBitVector0(self):
        """
        Display Name: FSN Bit Vector [31:0]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector0"])
        )

    @property
    def FsnBitVectorFsnBitVector1(self):
        """
        Display Name: FSN Bit Vector [63:32]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector1"])
        )

    @property
    def FsnBitVectorFsnBitVector2(self):
        """
        Display Name: FSN Bit Vector [95:64]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector2"])
        )

    @property
    def FsnBitVectorFsnBitVector3(self):
        """
        Display Name: FSN Bit Vector [127:96]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector3"])
        )

    @property
    def FsnBitVectorFsnBitVector4(self):
        """
        Display Name: FSN Bit Vector [159:128]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector4"])
        )

    @property
    def FsnBitVectorFsnBitVector5(self):
        """
        Display Name: FSN Bit Vector [191:160]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector5"])
        )

    @property
    def FsnBitVectorFsnBitVector6(self):
        """
        Display Name: FSN Bit Vector [223:192]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector6"])
        )

    @property
    def FsnBitVectorFsnBitVector7(self):
        """
        Display Name: FSN Bit Vector [255:224]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector7"])
        )

    @property
    def RnrBitVectorRnrBitVector0(self):
        """
        Display Name: RNR Bit Vector [31:0]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector0"])
        )

    @property
    def RnrBitVectorRnrBitVector1(self):
        """
        Display Name: RNR Bit Vector [63:32]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector1"])
        )

    @property
    def RnrBitVectorRnrBitVector2(self):
        """
        Display Name: RNR Bit Vector [95:64]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector2"])
        )

    @property
    def RnrBitVectorRnrBitVector3(self):
        """
        Display Name: RNR Bit Vector [127:96]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector3"])
        )

    @property
    def RnrBitVectorRnrBitVector4(self):
        """
        Display Name: RNR Bit Vector [159:128]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector4"])
        )

    @property
    def RnrBitVectorRnrBitVector5(self):
        """
        Display Name: RNR Bit Vector [191:160]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector5"])
        )

    @property
    def RnrBitVectorRnrBitVector6(self):
        """
        Display Name: RNR Bit Vector [223:192]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector6"])
        )

    @property
    def RnrBitVectorRnrBitVector7(self):
        """
        Display Name: RNR Bit Vector [255:224]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector7"])
        )

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
