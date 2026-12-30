package peta

import (
	"context"
	"fmt"

	"github.com/neo4j/neo4j-go-driver/v5/neo4j"
)

type Neo4jRepository struct {
	driver neo4j.DriverWithContext
}

func NewNeo4jRepository(d neo4j.DriverWithContext) *Neo4jRepository {
	return &Neo4jRepository{driver: d}
}

func (r *Neo4jRepository) GetGraph(ctx context.Context, workspace_id string) (*Graph, error) {
	session := r.driver.NewSession(ctx, neo4j.SessionConfig{AccessMode: neo4j.AccessModeRead})
	defer session.Close(ctx)

	result, err := session.ExecuteRead(ctx, func(tx neo4j.ManagedTransaction) (any, error) {
		query := `
			MATCH (:Workspace {id: $workspaceId})-[:CONTAINS]->(p:Paper)-[:DISCUSSES]->(t:Topic)
			WITH t, collect(p) AS papers, count(p) AS total
			WHERE total >= 2 AND total <= 50
			ORDER BY total DESC, t.name
			LIMIT 25
			UNWIND papers AS n
			MATCH (n)-[r:DISCUSSES]->(t)
			RETURN n, r, t AS m
		`

		res, err := tx.Run(ctx, query, map[string]any{"workspaceId": workspace_id})
		if err != nil {
			return nil, err
		}

		nodeMap := make(map[string]Node)
		var edges []Edge

		for res.Next(ctx) {
			rec := res.Record()

			nVal, _ := rec.Get("n")
			mVal, _ := rec.Get("m")
			rVal, _ := rec.Get("r")

			n, okN := nVal.(neo4j.Node)
			m, okM := mVal.(neo4j.Node)
			rel, okR := rVal.(neo4j.Relationship)
			if !okN || !okM || !okR {
				continue
			}

			addNode(nodeMap, n)
			addNode(nodeMap, m)

			edges = append(edges, Edge{
				Source: nodeID(n),
				Target: nodeID(m),
				Type:   rel.Type,
			})
		}
		if err := res.Err(); err != nil {
			return nil, err
		}

		nodes := make([]Node, 0, len(nodeMap))
		for _, node := range nodeMap {
			nodes = append(nodes, node)
		}

		return &Graph{Nodes: nodes, Edges: edges}, nil
	})

	if err != nil {
		return nil, fmt.Errorf("execute read graph: %w", err)
	}

	return result.(*Graph), nil
}

func nodeID(n neo4j.Node) string {
	if id, ok := n.Props["id"].(string); ok && id != "" {
		return id
	}
	return n.ElementId
}

func addNode(m map[string]Node, n neo4j.Node) {
	id := nodeID(n)
	if _, exists := m[id]; exists {
		return
	}

	label := id
	if title, ok := n.Props["title"].(string); ok && title != "" {
		label = title
	} else if name, ok := n.Props["name"].(string); ok && name != "" {
		label = name
	}

	nodeType := ""
	if len(n.Labels) > 0 {
		nodeType = n.Labels[0]
	}

	m[id] = Node{ID: id, Label: label, Type: nodeType}
}
