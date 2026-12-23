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


class State(Base):
    """
    The State class encapsulates a required state resource which will be retrieved from the server every time the property is accessed.
    """

    __slots__ = ()
    _SDM_NAME = "state"
    _SDM_ATT_MAP = {
        "SVcCC": "sVcCC",
        "SVcCF": "sVcCF",
        "VcExcessCreditFreedErr": "vcExcessCreditFreedErr",
        "VcState": "vcState",
    }
    _SDM_ENUM_MAP = {}

    def __init__(self, parent, list_op=False):
        super(State, self).__init__(parent, list_op)

    @property
    def SVcCC(self):
        # type: () -> int
        """
        Returns
        -------
        - number: S_VC_CC counter.
        """
        return self._get_attribute(self._SDM_ATT_MAP["SVcCC"])

    @property
    def SVcCF(self):
        # type: () -> int
        """
        Returns
        -------
        - number: S_VC_CF counter.
        """
        return self._get_attribute(self._SDM_ATT_MAP["SVcCF"])

    @property
    def VcExcessCreditFreedErr(self):
        # type: () -> str
        """
        Returns
        -------
        - str: Indicates whether an excess-credit-freed condition was detected when sender credit mode is per vc.
        """
        return self._get_attribute(self._SDM_ATT_MAP["VcExcessCreditFreedErr"])

    @property
    def VcState(self):
        # type: () -> str
        """
        Returns
        -------
        - str: Current operational state of this VC.
        """
        return self._get_attribute(self._SDM_ATT_MAP["VcState"])

    def find(self, SVcCC=None, SVcCF=None, VcExcessCreditFreedErr=None, VcState=None):
        # type: (int, int, str, str) -> State
        """Finds and retrieves state resources from the server.

        All named parameters are evaluated on the server using regex. The named parameters can be used to selectively retrieve state resources from the server.
        To retrieve an exact match ensure the parameter value starts with ^ and ends with $
        By default the find method takes no parameters and will retrieve all state resources from the server.

        Args
        ----
        - SVcCC (number): S_VC_CC counter.
        - SVcCF (number): S_VC_CF counter.
        - VcExcessCreditFreedErr (str): Indicates whether an excess-credit-freed condition was detected when sender credit mode is per vc.
        - VcState (str): Current operational state of this VC.

        Returns
        -------
        - self: This instance with matching state resources retrieved from the server available through an iterator or index

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._select(self._map_locals(self._SDM_ATT_MAP, locals()))

    def read(self, href):
        """Retrieves a single instance of state data from the server.

        Args
        ----
        - href (str): An href to the instance to be retrieved

        Returns
        -------
        - self: This instance with the state resources from the server available through an iterator or index

        Raises
        ------
        - NotFoundError: The requested resource does not exist on the server
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._read(href)
