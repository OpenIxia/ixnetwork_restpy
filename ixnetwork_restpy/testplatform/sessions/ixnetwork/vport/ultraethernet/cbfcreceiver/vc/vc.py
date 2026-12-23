# MIT LICENSE
#
# Copyright 1997 - 2020 by IXIA Keysight
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"),
# to deal in the Software without restriction, including without limitation
# the rights to use, copy, modify, merge, publish, distribute, sublicense,
# and/or sell copies of the Software, and to permit persons to whom the
# Software is furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.
import sys
from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files

if sys.version_info >= (3, 5):
    from typing import List, Any, Union


class Vc(Base):
    """
    The Vc class encapsulates a list of vc resources that are managed by the user.
    A list of resources can be retrieved from the server using the Vc.find() method.
    The list can be managed by using the Vc.add() and Vc.remove() methods.
    """

    __slots__ = ()
    _SDM_NAME = "vc"
    _SDM_ATT_MAP = {
        "EsunCos": "esunCos",
        "VcCreditLimit": "vcCreditLimit",
        "VcDrainRate": "vcDrainRate",
        "VcDrainRateActual": "vcDrainRateActual",
        "VcDscpMapping": "vcDscpMapping",
        "VcId": "vcId",
        "VcMode": "vcMode",
        "VcVlanPcpMappingDEI0": "vcVlanPcpMappingDEI0",
        "VcVlanPcpMappingDEI1": "vcVlanPcpMappingDEI1",
    }
    _SDM_ENUM_MAP = {
        "vcMode": ["lossLess", "bestEffort"],
    }

    def __init__(self, parent, list_op=False):
        super(Vc, self).__init__(parent, list_op)

    @property
    def State(self):
        """
        Returns
        -------
        - obj(ixnetwork_restpy.testplatform.sessions.ixnetwork.vport.ultraethernet.cbfcreceiver.vc.state.state.State): An instance of the State class

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        from ixnetwork_restpy.testplatform.sessions.ixnetwork.vport.ultraethernet.cbfcreceiver.vc.state.state import (
            State,
        )

        if len(self._object_properties) > 0:
            if self._properties.get("State", None) is not None:
                return self._properties.get("State")
        return State(self)._select()

    @property
    def EsunCos(self):
        # type: () -> str
        """
        Returns
        -------
        - str: ESUN EH-CoS values (0-7) mapped to this VC.
        """
        return self._get_attribute(self._SDM_ATT_MAP["EsunCos"])

    @EsunCos.setter
    def EsunCos(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["EsunCos"], value)

    @property
    def VcCreditLimit(self):
        # type: () -> int
        """
        Returns
        -------
        - number: Credit limit when credit mode is per vc. Range: [0, 524287].
        """
        return self._get_attribute(self._SDM_ATT_MAP["VcCreditLimit"])

    @VcCreditLimit.setter
    def VcCreditLimit(self, value):
        # type: (int) -> None
        self._set_attribute(self._SDM_ATT_MAP["VcCreditLimit"], value)

    @property
    def VcDrainRate(self):
        # type: () -> int
        """
        Returns
        -------
        - number: User desired drain rate for this VC in terms of line rate percentage. Range: [0, 100000].
        """
        return self._get_attribute(self._SDM_ATT_MAP["VcDrainRate"])

    @VcDrainRate.setter
    def VcDrainRate(self, value):
        # type: (int) -> None
        self._set_attribute(self._SDM_ATT_MAP["VcDrainRate"], value)

    @property
    def VcDrainRateActual(self):
        # type: () -> int
        """
        Returns
        -------
        - number: Actual configured drain rate for this VC in terms of line rate percentage.
        """
        return self._get_attribute(self._SDM_ATT_MAP["VcDrainRateActual"])

    @property
    def VcDscpMapping(self):
        # type: () -> str
        """
        Returns
        -------
        - str: IPv4/IPv6 DSCP values mapped to this VC.
        """
        return self._get_attribute(self._SDM_ATT_MAP["VcDscpMapping"])

    @VcDscpMapping.setter
    def VcDscpMapping(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["VcDscpMapping"], value)

    @property
    def VcId(self):
        # type: () -> int
        """
        Returns
        -------
        - number: VC ID (zero-based index within the port).
        """
        return self._get_attribute(self._SDM_ATT_MAP["VcId"])

    @property
    def VcMode(self):
        # type: () -> str
        """
        Returns
        -------
        - str(lossLess | bestEffort): Selects the VC Mode.
        """
        return self._get_attribute(self._SDM_ATT_MAP["VcMode"])

    @VcMode.setter
    def VcMode(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["VcMode"], value)

    @property
    def VcVlanPcpMappingDEI0(self):
        # type: () -> str
        """
        Returns
        -------
        - str: VLAN PCP values (DEI=0) mapped to this VC.
        """
        return self._get_attribute(self._SDM_ATT_MAP["VcVlanPcpMappingDEI0"])

    @VcVlanPcpMappingDEI0.setter
    def VcVlanPcpMappingDEI0(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["VcVlanPcpMappingDEI0"], value)

    @property
    def VcVlanPcpMappingDEI1(self):
        # type: () -> str
        """
        Returns
        -------
        - str: VLAN PCP values (DEI=1) mapped to this VC.
        """
        return self._get_attribute(self._SDM_ATT_MAP["VcVlanPcpMappingDEI1"])

    @VcVlanPcpMappingDEI1.setter
    def VcVlanPcpMappingDEI1(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["VcVlanPcpMappingDEI1"], value)

    def update(
        self,
        EsunCos=None,
        VcCreditLimit=None,
        VcDrainRate=None,
        VcDscpMapping=None,
        VcMode=None,
        VcVlanPcpMappingDEI0=None,
        VcVlanPcpMappingDEI1=None,
    ):
        # type: (str, int, int, str, str, str, str) -> Vc
        """Updates vc resource on the server.

        Args
        ----
        - EsunCos (str): ESUN EH-CoS values (0-7) mapped to this VC.
        - VcCreditLimit (number): Credit limit when credit mode is per vc. Range: [0, 524287].
        - VcDrainRate (number): User desired drain rate for this VC in terms of line rate percentage. Range: [0, 100000].
        - VcDscpMapping (str): IPv4/IPv6 DSCP values mapped to this VC.
        - VcMode (str(lossLess | bestEffort)): Selects the VC Mode.
        - VcVlanPcpMappingDEI0 (str): VLAN PCP values (DEI=0) mapped to this VC.
        - VcVlanPcpMappingDEI1 (str): VLAN PCP values (DEI=1) mapped to this VC.

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._update(self._map_locals(self._SDM_ATT_MAP, locals()))

    def add(
        self,
        EsunCos=None,
        VcCreditLimit=None,
        VcDrainRate=None,
        VcDscpMapping=None,
        VcMode=None,
        VcVlanPcpMappingDEI0=None,
        VcVlanPcpMappingDEI1=None,
    ):
        # type: (str, int, int, str, str, str, str) -> Vc
        """Adds a new vc resource on the server and adds it to the container.

        Args
        ----
        - EsunCos (str): ESUN EH-CoS values (0-7) mapped to this VC.
        - VcCreditLimit (number): Credit limit when credit mode is per vc. Range: [0, 524287].
        - VcDrainRate (number): User desired drain rate for this VC in terms of line rate percentage. Range: [0, 100000].
        - VcDscpMapping (str): IPv4/IPv6 DSCP values mapped to this VC.
        - VcMode (str(lossLess | bestEffort)): Selects the VC Mode.
        - VcVlanPcpMappingDEI0 (str): VLAN PCP values (DEI=0) mapped to this VC.
        - VcVlanPcpMappingDEI1 (str): VLAN PCP values (DEI=1) mapped to this VC.

        Returns
        -------
        - self: This instance with all currently retrieved vc resources using find and the newly added vc resources available through an iterator or index

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))

    def remove(self):
        """Deletes all the contained vc resources in this instance from the server.

        Raises
        ------
        - NotFoundError: The requested resource does not exist on the server
        - ServerError: The server has encountered an uncategorized error condition
        """
        self._delete()

    def find(
        self,
        EsunCos=None,
        VcCreditLimit=None,
        VcDrainRate=None,
        VcDrainRateActual=None,
        VcDscpMapping=None,
        VcId=None,
        VcMode=None,
        VcVlanPcpMappingDEI0=None,
        VcVlanPcpMappingDEI1=None,
    ):
        # type: (str, int, int, int, str, int, str, str, str) -> Vc
        """Finds and retrieves vc resources from the server.

        All named parameters are evaluated on the server using regex. The named parameters can be used to selectively retrieve vc resources from the server.
        To retrieve an exact match ensure the parameter value starts with ^ and ends with $
        By default the find method takes no parameters and will retrieve all vc resources from the server.

        Args
        ----
        - EsunCos (str): ESUN EH-CoS values (0-7) mapped to this VC.
        - VcCreditLimit (number): Credit limit when credit mode is per vc. Range: [0, 524287].
        - VcDrainRate (number): User desired drain rate for this VC in terms of line rate percentage. Range: [0, 100000].
        - VcDrainRateActual (number): Actual configured drain rate for this VC in terms of line rate percentage.
        - VcDscpMapping (str): IPv4/IPv6 DSCP values mapped to this VC.
        - VcId (number): VC ID (zero-based index within the port).
        - VcMode (str(lossLess | bestEffort)): Selects the VC Mode.
        - VcVlanPcpMappingDEI0 (str): VLAN PCP values (DEI=0) mapped to this VC.
        - VcVlanPcpMappingDEI1 (str): VLAN PCP values (DEI=1) mapped to this VC.

        Returns
        -------
        - self: This instance with matching vc resources retrieved from the server available through an iterator or index

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._select(self._map_locals(self._SDM_ATT_MAP, locals()))

    def read(self, href):
        """Retrieves a single instance of vc data from the server.

        Args
        ----
        - href (str): An href to the instance to be retrieved

        Returns
        -------
        - self: This instance with the vc resources from the server available through an iterator or index

        Raises
        ------
        - NotFoundError: The requested resource does not exist on the server
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._read(href)
