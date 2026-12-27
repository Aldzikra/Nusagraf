from dataclasses import dataclass

@dataclass(frozen=True)
class WorkspaceResult:
    papers: int
    extracted: int
    
    