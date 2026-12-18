package tanya

import (
	"context"
	"fmt"

	"github.com/neo4j/neo4j-go-driver/v5/neo4j"
)

type Neo4jRepository struct {
	driver neo4j.DriverWithContext
}

func NewNeo4jRepository(driver neo4j.DriverWithContext) *Neo4jRepository {
	return &Neo4jRepository{driver: driver}
}

func (r *Neo4jRepository) FindRelevant(ctx context.Context, query string, limit int) ([]Source, error) {
	const q = `
		CALL db.index.fulltext.queryNodes("paper_text", $query)
		YIELD node, score
		RETURN
			node.id                     AS id,
			node.title                  AS title,
			coalesce(node.year, 0)      AS year,
			coalesce(node.abstract, "") AS abstract,
			coalesce(node.doi, "")      AS doi
		ORDER BY score DESC
		LIMIT $limit
	`

	params := map[string]any{
		"query": query,
		"limit": limit,
	}

	result, err := neo4j.ExecuteQuery(ctx, r.driver, q, params, neo4j.EagerResultTransformer)
	if err != nil {
		return nil, fmt.Errorf("query relevant papers: %w", err)
	}

	sources := make([]Source, 0, len(result.Records))
	for _, record := range result.Records {
		row := record.AsMap()
		sources = append(sources, Source{
			ID:       row["id"].(string),
			Title:    row["title"].(string),
			Year:     int(row["year"].(int64)),
			Abstract: row["abstract"].(string),
			DOI:      row["doi"].(string),
		})
	}

	return sources, nil
}
