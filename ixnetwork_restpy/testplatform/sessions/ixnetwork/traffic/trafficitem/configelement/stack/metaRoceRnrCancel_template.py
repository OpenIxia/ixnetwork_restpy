from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class MetaRoceRnrCancel(Base):
    __slots__ = ()
    _SDM_NAME = "metaRoceRnrCancel"
    _SDM_ATT_MAP = {
        "RnrCancelFlowsAvailable": "metaRoceRnrCancel.rnrCancel.flowsAvailable-1",
        "RnrCancelTag": "metaRoceRnrCancel.rnrCancel.tag-2",
        "RnrCancelPostedCsn": "metaRoceRnrCancel.rnrCancel.postedCsn-3",
        "RnrCancelReserved": "metaRoceRnrCancel.rnrCancel.reserved-4",
        "RnrCancelRateHints": "metaRoceRnrCancel.rnrCancel.rateHints-5",
    }

    def __init__(self, parent, list_op=False):
        super(MetaRoceRnrCancel, self).__init__(parent, list_op)

    @property
    def RnrCancelFlowsAvailable(self):
        """
        Display Name: Flows Available
        Default Value: 1
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrCancelFlowsAvailable"])
        )

    @property
    def RnrCancelTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["RnrCancelTag"]))

    @property
    def RnrCancelPostedCsn(self):
        """
        Display Name: Posted CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrCancelPostedCsn"])
        )

    @property
    def RnrCancelReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrCancelReserved"])
        )

    @property
    def RnrCancelRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrCancelRateHints"])
        )

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
