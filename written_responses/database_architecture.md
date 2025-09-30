# Database Architecture

## Overview
The basketball analytics database is designed using a normalized PostgreSQL schema to store and access player performance data across games and actions.

## Schema Design

### Core Entities
- Teams: Stores team information (team_id, name)
- Players: Player details linked to teams (player_id, name, team_id)
- Games: Game data with dates (game_id, date)

### Action Data
- Shots: Shot attempts with location, points scored, and foul information
- Passes: Pass attempts with start/end coordinates, completion status, and assist potential
- Turnovers: Turnovers with the locations

### Design Decisions
1. Normalized Structure: Separate tables for each entity type to eliminate redundancy
2. Foreign Key Relationships: Databases are connected to keep data consistent (delete team then players deleted too)
3. Action Type Standardization: Consistent action_type field across all performance tables (Pick & Roll, Isolation, Post-up, Off-Ball Screen)
4. Coordinate System: X/Y coordinates as floats representing feet from the basket
5. Primary Keys: Use original IDs from source data to maintain traceability

### Relationships
- Players belong to Teams (many-to-one)
- Performance events (Shots, Passes, Turnovers) belong to both Players and Games
- All tables use CASCADE deletion to maintain consistency
