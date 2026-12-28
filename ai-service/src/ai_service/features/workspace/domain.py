from dataclasses import dataclass

@dataclass(frozen=True)
class WorkspaceResult:
    papers: int
    extracted: int
    
@dataclass(frozen=True)
class WorkspaceProgress:
    status: str
    papers: int
    extracted: int