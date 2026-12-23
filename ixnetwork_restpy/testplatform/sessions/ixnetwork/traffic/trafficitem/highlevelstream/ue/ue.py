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


class Ue(Base):
    """This object specifies the UE properties.
    The Ue class encapsulates a required ue resource which will be retrieved from the server every time the property is accessed.
    """

    __slots__ = ()
    _SDM_NAME = "ue"
    _SDM_ATT_MAP = {
        "CbfcManualVcId": "cbfcManualVcId",
        "CbfcVcAssignmentMode": "cbfcVcAssignmentMode",
        "LlrEligible": "llrEligible",
    }
    _SDM_ENUM_MAP = {
        "cbfcVcAssignmentMode": ["none", "manual", "auto"],
    }

    def __init__(self, parent, list_op=False):
        super(Ue, self).__init__(parent, list_op)

    @property
    def CbfcManualVcId(self):
        # type: () -> str
        """
        Returns
        -------
        - str: Specifies the CBFC sender VC ID to use when Cbfc Vc Assignment Mode is Manual. Blank if unset.
        """
        return self._get_attribute(self._SDM_ATT_MAP["CbfcManualVcId"])

    @CbfcManualVcId.setter
    def CbfcManualVcId(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["CbfcManualVcId"], value)

    @property
    def CbfcVcAssignmentMode(self):
        # type: () -> str
        """
        Returns
        -------
        - str(none | manual | auto): Specifies how the CBFC sender VC ID is assigned for this UE stream.
        """
        return self._get_attribute(self._SDM_ATT_MAP["CbfcVcAssignmentMode"])

    @CbfcVcAssignmentMode.setter
    def CbfcVcAssignmentMode(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["CbfcVcAssignmentMode"], value)

    @property
    def LlrEligible(self):
        # type: () -> bool
        """
        Returns
        -------
        - bool: If enabled, enables the UE Link Layer Retry if applicable for the port.
        """
        return self._get_attribute(self._SDM_ATT_MAP["LlrEligible"])

    @LlrEligible.setter
    def LlrEligible(self, value):
        # type: (bool) -> None
        self._set_attribute(self._SDM_ATT_MAP["LlrEligible"], value)

    def update(self, CbfcManualVcId=None, CbfcVcAssignmentMode=None, LlrEligible=None):
        # type: (str, str, bool) -> Ue
        """Updates ue resource on the server.

        Args
        ----
        - CbfcManualVcId (str): Specifies the CBFC sender VC ID to use when Cbfc Vc Assignment Mode is Manual. Blank if unset.
        - CbfcVcAssignmentMode (str(none | manual | auto)): Specifies how the CBFC sender VC ID is assigned for this UE stream.
        - LlrEligible (bool): If enabled, enables the UE Link Layer Retry if applicable for the port.

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._update(self._map_locals(self._SDM_ATT_MAP, locals()))

    def find(self, CbfcManualVcId=None, CbfcVcAssignmentMode=None, LlrEligible=None):
        # type: (str, str, bool) -> Ue
        """Finds and retrieves ue resources from the server.

        All named parameters are evaluated on the server using regex. The named parameters can be used to selectively retrieve ue resources from the server.
        To retrieve an exact match ensure the parameter value starts with ^ and ends with $
        By default the find method takes no parameters and will retrieve all ue resources from the server.

        Args
        ----
        - CbfcManualVcId (str): Specifies the CBFC sender VC ID to use when Cbfc Vc Assignment Mode is Manual. Blank if unset.
        - CbfcVcAssignmentMode (str(none | manual | auto)): Specifies how the CBFC sender VC ID is assigned for this UE stream.
        - LlrEligible (bool): If enabled, enables the UE Link Layer Retry if applicable for the port.

        Returns
        -------
        - self: This instance with matching ue resources retrieved from the server available through an iterator or index

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._select(self._map_locals(self._SDM_ATT_MAP, locals()))

    def read(self, href):
        """Retrieves a single instance of ue data from the server.

        Args
        ----
        - href (str): An href to the instance to be retrieved

        Returns
        -------
        - self: This instance with the ue resources from the server available through an iterator or index

        Raises
        ------
        - NotFoundError: The requested resource does not exist on the server
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._read(href)
