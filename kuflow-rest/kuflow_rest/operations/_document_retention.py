#
# MIT License
#
# Copyright (c) 2022 KuFlow
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
#


from ..utils import parse_kuflow_file


def check_document_content_not_deleted(document_uri: str) -> None:
    """Raise a ValueError when the document uri is a ``kuflow-file:`` reference with ``deleted-at``.

    Its content was deleted by the document retention of its process definition, so the API would answer ``404``.
    A plain ``ku:`` uri, or a reference without ``deleted-at``, passes.
    """
    kuflow_file = parse_kuflow_file(document_uri)
    if kuflow_file is not None and kuflow_file.deleted_at is not None:
        raise ValueError(
            f"The document {kuflow_file.name or kuflow_file.uri} was deleted by the document retention on "
            f"{kuflow_file.deleted_at.isoformat()}"
        )
