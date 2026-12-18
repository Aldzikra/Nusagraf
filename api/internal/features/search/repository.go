package search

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

func (r *Neo4jRepository) FindPapersByQuery(ctx context.Context, query string, limit int) ([]Paper, error) {
	const q = `
		CALL db.index.fulltext.queryNodes("paper_text", $query)
		YIELD node, score
		RETURN
			node.id                         AS id,
			node.title                      AS title,
			coalesce(node.year, 0)          AS year,
			coalesce(node.abstract, "")     AS abstract,
			coalesce(node.doi, "")          AS doi,
			coalesce(node.citedByCount, 0)  AS citedByCount,
			coalesce(node.language, "")     AS language
		ORDER BY score DESC
		LIMIT $limit
	`

	result, err := neo4j.ExecuteQuery(ctx, r.driver, q, map[string]any{"query": query, "limit": limit}, neo4j.EagerResultTransformer)
	if err != nil {
		return nil, fmt.Errorf("find papers: %w", err)
	}

	papers := make([]Paper, 0, len(result.Records))

	for _, record := range result.Records {
		row := record.AsMap()

		paper := Paper{
			ID:           row["id"].(string),
			Title:        row["title"].(string),
			Year:         int(row["year"].(int64)),
			Abstract:     row["abstract"].(string),
			DOI:          row["doi"].(string),
			CitedByCount: int(row["citedByCount"].(int64)),
			Language:     row["language"].(string),
		}

		papers = append(papers, paper)
	}

	return papers, nil
}
