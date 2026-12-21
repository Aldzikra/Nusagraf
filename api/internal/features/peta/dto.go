package peta

type NodeRes struct {
	ID    string `json:"id"`
	Label string `json:"label"`
	Type  string `json:"type"`
}

type EdgeRes struct {
	Source string `json:"source"`
	Target string `json:"target"`
	Type   string `json:"type"`
}

type GraphRes struct {
	Nodes []NodeRes `json:"nodes"`
	Edges []EdgeRes `json:"edges"`
}

func ToGraphRes(g *Graph) GraphRes {
	nodes := make([]NodeRes, len(g.Nodes))
	for i, n := range g.Nodes {
		nodes[i] = NodeRes{
			ID:    n.ID,
			Label: n.Label,
			Type:  n.Type,
		}
	}

	edges := make([]EdgeRes, len(g.Edges))
	for i, e := range g.Edges {
		edges[i] = EdgeRes{
			Source: e.Source,
			Target: e.Target,
			Type:   e.Type,
		}
	}

	return GraphRes{Nodes: nodes, Edges: edges}
}
