# /// script
# requires-python = ">=3.15"
# dependencies = [
#     "niquests>=3.21.6",
# ]
#
# [tool.ty.environment]
# root = [".."]
# ///
"""Vendor a copy of [spec-ast/mosaic-schema-python.json][1].

TODO @dangotbanned: generate the schema and consume it on the same repo/branch.

[1]: https://github.com/uwdata/mosaic/blob/9bd976a6ca55c775883db3e8d4d88ccb58780c29/packages/vgplot/spec-ast/mosaic-schema-python.json
"""

from __future__ import annotations

from typing import TYPE_CHECKING, LiteralString, TypedDict

import niquests

from tools import fs, serde

if TYPE_CHECKING:
    from tools.common import Base64Str

ORG_NAME = "uwdata"
REPO_NAME = "mosaic"
TS_PACKAGE_NAME = "spec-ast"
SCHEMA_FILE_NAME = "mosaic-schema-python.json"
REPO_PATH = f"{ORG_NAME}/{REPO_NAME}"
REF = "16f5cbc276215d51e9b454f7a52fcd5c3bd31935"


class ContentResponse(TypedDict):
    content: Base64Str


def get(package: LiteralString, file: LiteralString, ref: LiteralString) -> ContentResponse:
    url = f"https://api.github.com/repos/{REPO_PATH}/contents/packages/vgplot/{package}/{file}?ref={ref}"
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2026-03-10"}
    with niquests.Session() as s:
        resp = s.get(url, headers=headers)
        return resp.raise_for_status().json()


if __name__ == "__main__":
    body = get(TS_PACKAGE_NAME, SCHEMA_FILE_NAME, REF)
    serde.write_json_base64(fs.SPEC_PYTHON / SCHEMA_FILE_NAME, body["content"])
