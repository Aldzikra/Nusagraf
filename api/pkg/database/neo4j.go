package database

import (
	"context"
	"fmt"
	"log"

	"github.com/neo4j/neo4j-go-driver/v5/neo4j"
)

func ConnectGraph(Uri, User, Password string) (neo4j.DriverWithContext, error) {
	ctx := context.Background()

	driver, err := neo4j.NewDriverWithContext(Uri, neo4j.BasicAuth(User, Password, ""))
	if err != nil {
		return nil, fmt.Errorf("create neo4j driver: %w", err)
	}

	err = driver.VerifyConnectivity(ctx)
	if err != nil {
		driver.Close(ctx)
		return nil, fmt.Errorf("connect to neo4j driver: %w", err)
	}

	log.Println("successfully connected to Neo4j driver")
	return driver, nil
}
