import json
import os
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime


class ProjectManager:
    def __init__(self):
        self.projects_file = Path("data/projects.json")
        self.projects = self._load_projects()
    
    def _load_projects(self) -> List[Dict]:
        """Load projects from JSON file"""
        if self.projects_file.exists():
            try:
                with open(self.projects_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading projects: {e}")
                return []
        else:
            # Initialize with sample projects
            sample_projects = [
                {
                    "id": 1,
                    "title": "AI Research",
                    "description": "Exploring BERT models for literature analysis",
                    "created_at": datetime.now().isoformat(),
                    "papers_count": 0,
                    "papers": []
                },
                {
                    "id": 2,
                    "title": "Reproducibility Score",
                    "description": "Scoring scientific papers using ML",
                    "created_at": datetime.now().isoformat(),
                    "papers_count": 0,
                    "papers": []
                }
            ]
            self._save_projects(sample_projects)
            return sample_projects
    
    def _save_projects(self, projects: List[Dict]):
        """Save projects to JSON file"""
        os.makedirs("data", exist_ok=True)
        with open(self.projects_file, 'w', encoding='utf-8') as f:
            json.dump(projects, f, indent=2)
    
    def get_projects(self) -> List[Dict]:
        """Get all projects"""
        return self.projects
    
    def get_project(self, project_id: int) -> Optional[Dict]:
        """Get a specific project by ID"""
        for project in self.projects:
            if project['id'] == project_id:
                return project
        return None
    
    def create_project(self, title: str, description: str) -> Dict:
        """Create a new project"""
        # Generate new ID
        max_id = max([p['id'] for p in self.projects]) if self.projects else 0
        new_id = max_id + 1
        
        project = {
            "id": new_id,
            "title": title,
            "description": description,
            "created_at": datetime.now().isoformat(),
            "papers_count": 0,
            "papers": []
        }
        
        self.projects.append(project)
        self._save_projects(self.projects)
        return project
    
    def update_project(self, project_id: int, title: Optional[str] = None, 
                      description: Optional[str] = None) -> bool:
        """Update a project"""
        for project in self.projects:
            if project['id'] == project_id:
                if title:
                    project['title'] = title
                if description:
                    project['description'] = description
                self._save_projects(self.projects)
                return True
        return False
    
    def delete_project(self, project_id: int) -> bool:
        """Delete a project"""
        self.projects = [p for p in self.projects if p['id'] != project_id]
        self._save_projects(self.projects)
        return True
    
    def add_paper_to_project(self, project_id: int, paper: Dict) -> bool:
        """Add a paper to a project"""
        for project in self.projects:
            if project['id'] == project_id:
                project['papers'].append(paper)
                project['papers_count'] = len(project['papers'])
                self._save_projects(self.projects)
                return True
        return False
    
    def remove_paper_from_project(self, project_id: int, paper_id: str) -> bool:
        """Remove a paper from a project"""
        for project in self.projects:
            if project['id'] == project_id:
                project['papers'] = [p for p in project['papers'] if p.get('id') != paper_id]
                project['papers_count'] = len(project['papers'])
                self._save_projects(self.projects)
                return True
        return False
