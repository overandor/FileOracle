import os
import hashlib
from datetime import datetime, timezone
from typing import List, Dict, Any

# Import merkle utilities from hdar_core if available
try:
    from hdar_core.crypto.merkle import MerkleTree
except ImportError:
    MerkleTree = None  # Fallback placeholder


def file_hash(path: str) -> str:
    """Compute SHA‑256 hash of a file's contents."""
    h = hashlib.sha256()
    try:
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                h.update(chunk)
        return h.hexdigest()
    except Exception:
        return "error_reading_file"


def attestation_record(file_hash_val: str) -> Dict[str, Any]:
    """Create a simple provenance/attestation record for a file."""
    return {
        "hash": file_hash_val,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "issuer": "FileOracle",
        "method": "sha256",
    }


def build_graph(root_path: str) -> Dict[str, Any]:
    """Scan ``root_path`` and build a node/edge graph.

    Nodes represent files and directories. Edges represent parent‑child
    relationships. Each node includes provenance metadata.
    """
    nodes: List[Dict[str, Any]] = []
    edges: List[Dict[str, Any]] = []

    path_to_id: Dict[str, int] = {}
    uid = 0

    abs_root = os.path.abspath(root_path)

    for dirpath, dirnames, filenames in os.walk(abs_root):
        # Add directory node if not present
        if dirpath not in path_to_id:
            dir_id = uid
            path_to_id[dirpath] = dir_id
            uid += 1
            nodes.append({
                "id": dir_id,
                "type": "directory",
                "path": os.path.relpath(dirpath, abs_root),
                "size": None,
                "provenance": attestation_record("directory"),
            })
        else:
            dir_id = path_to_id[dirpath]

        # Edge from parent directory if parent exists in our map
        parent = os.path.abspath(os.path.join(dirpath, os.pardir))
        if parent in path_to_id:
            edges.append({"source": path_to_id[parent], "target": dir_id})

        # Files
        for fname in filenames:
            fpath = os.path.join(dirpath, fname)
            f_id = uid
            path_to_id[fpath] = f_id
            uid += 1
            try:
                size = os.path.getsize(fpath)
                fhash = file_hash(fpath)
                prov = attestation_record(fhash)
            except Exception:
                size = None
                prov = attestation_record("error")

            nodes.append({
                "id": f_id,
                "type": "file",
                "path": os.path.relpath(fpath, abs_root),
                "size": size,
                "provenance": prov,
            })
            edges.append({"source": dir_id, "target": f_id})

    # Compute Merkle root over all valid file hashes
    file_hashes = [
        n["provenance"]["hash"]
        for n in nodes
        if n["type"] == "file" and n["provenance"]["hash"] not in ("error", "error_reading_file")
    ]
    merkle_root = None
    if MerkleTree is not None and file_hashes:
        try:
            tree = MerkleTree(file_hashes)
            merkle_root = tree.root_hash
        except Exception:
            merkle_root = None

    return {"nodes": nodes, "edges": edges, "merkle_root": merkle_root}
