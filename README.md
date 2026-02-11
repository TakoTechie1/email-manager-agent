# 📧 Email Manager Agent

An intelligent AI agent that automates email management, document analysis, and task extraction using Claude. Powered by multi-agent architecture for handling complex workflows.

## 🚀 Features

### Email Management
- **Smart Email Parsing**: Automatically extract sender, subject, content, and attachments
- - **Priority Classification**: AI-powered importance detection (High, Medium, Low)
  - - **Category Detection**: Auto-categorize emails (Work, Personal, Promotions, etc.)
    - - **Action Extraction**: Identify required actions and deadlines from email content
     
      - ### Document Analysis
      - - **PDF & Document Processing**: Extract text and tables from various document formats
        - - **Content Summarization**: Generate concise summaries of long documents
          - - **Key Information Extraction**: Identify important dates, contacts, and action items
            - - **Attachment Handling**: Intelligently process email attachments
             
              - ### Task Management
              - - **Automated Task Extraction**: Extract tasks and deadlines from emails
                - - **Calendar Integration**: Sync extracted tasks with your calendar
                  - - **Reminder Generation**: Create intelligent reminders based on content
                    - - **Priority Suggestions**: AI-powered task prioritization
                     
                      - ## 🛠 Tech Stack
                     
                      - - **Python 3.10+**: Core language
                        - - **Claude API**: AI backbone for intelligent processing
                          - - **LangChain**: Agent orchestration framework
                            - - **Gmail & Outlook APIs**: Email integration
                              - - **PyPDF2 & python-docx**: Document processing
                                - - **SQLAlchemy**: Data persistence
                                 
                                  - ## 📋 Architecture
                                 
                                  - ```
                                    Email Manager Agent
                                    ├── Email Parser Agent
                                    │   ├── Message Extractor
                                    │   ├── Attachment Handler
                                    │   └── Metadata Processor
                                    ├── Document Analyzer Agent
                                    │   ├── PDF Parser
                                    │   ├── Text Extractor
                                    │   └── Content Summarizer
                                    └── Task Manager Agent
                                        ├── Task Extractor
                                        ├── Priority Classifier
                                        └── Calendar Sync
                                    ```

                                    ## 🔧 Installation

                                    ```bash
                                    # Clone repository
                                    git clone https://github.com/yourusername/email-manager-agent.git
                                    cd email-manager-agent

                                    # Install dependencies
                                    pip install -r requirements.txt

                                    # Set up environment variables
                                    cp .env.example .env
                                    # Edit .env with your API keys and credentials
                                    ```

                                    ## 📖 Usage

                                    ### Basic Email Processing

                                    ```python
                                    from src.agents.email_parser import EmailParserAgent

                                    # Initialize agent
                                    email_agent = EmailParserAgent(api_key="your-api-key")

                                    # Process email
                                    result = email_agent.process_email({
                                        "sender": "user@example.com",
                                        "subject": "Project Update - Q1 Goals",
                                        "body": "Please review the attached proposal...",
                                        "attachments": ["proposal.pdf"]
                                    })

                                    print(result)
                                    # Output:
                                    # {
                                    #   "priority": "High",
                                    #   "category": "Work",
                                    #   "summary": "Project update with Q1 goals proposal",
                                    #   "actions": [
                                    #       {"task": "Review proposal", "deadline": "2024-02-15"}
                                    #   ],
                                    #   "documents": [...]
                                    # }
                                    ```

                                    ### Document Analysis

                                    ```python
                                    from src.agents.document_analyzer import DocumentAnalyzerAgent

                                    analyzer = DocumentAnalyzerAgent(api_key="your-api-key")

                                    # Analyze PDF
                                    analysis = analyzer.analyze_document("proposal.pdf")

                                    print(analysis)
                                    # {
                                    #   "title": "Q1 Project Proposal",
                                    #   "summary": "...",
                                    #   "key_dates": ["2024-02-15", "2024-03-20"],
                                    #   "action_items": [...],
                                    #   "contacts": [...]
                                    # }
                                    ```

                                    ### Calendar Integration

                                    ```python
                                    from src.agents.task_extractor import TaskExtractor

                                    extractor = TaskExtractor(api_key="your-api-key")

                                    # Extract and sync tasks
                                    tasks = extractor.extract_and_sync_tasks(email_content)

                                    # Tasks are automatically added to your calendar
                                    ```

                                    ## 🧪 Testing

                                    ```bash
                                    # Run test suite
                                    pytest tests/

                                    # Run with coverage
                                    pytest --cov=src tests/

                                    # Test specific agent
                                    pytest tests/test_agents.py::TestEmailParser -v
                                    ```

                                    ## 📚 Examples

                                    Check the `examples/` directory for:
                                    - `demo.py` - Quick start guide
                                    - - `email_workflow.py` - Complete email processing pipeline
                                      - - `batch_processing.py` - Process multiple emails efficiently
                                       
                                        - ## 🤝 Contributing
                                       
                                        - Contributions are welcome! Please:
                                       
                                        - 1. Fork the repository
                                          2. 2. Create a feature branch (`git checkout -b feature/amazing-feature`)
                                             3. 3. Commit changes (`git commit -m 'Add amazing feature'`)
                                                4. 4. Push to branch (`git push origin feature/amazing-feature`)
                                                   5. 5. Open a Pull Request
                                                     
                                                      6. ## 📄 License
                                                     
                                                      7. This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
                                                     
                                                      8. ## 🙋 Support
                                                     
                                                      9. - **Documentation**: Check `/docs` folder
                                                         - - **Issues**: Report bugs via GitHub Issues
                                                           - - **Discussions**: Ask questions in GitHub Discussions
                                                            
                                                             - ## 🗺 Roadmap
                                                            
                                                             - - [ ] Web UI dashboard
                                                               - [ ] - [ ] Slack integration
                                                               - [ ] - [ ] Microsoft Teams integration
                                                               - [ ] - [ ] Advanced NLP for sentiment analysis
                                                               - [ ] - [ ] Custom training on your emails
                                                               - [ ] - [ ] Mobile app support
                                                              
                                                               - [ ] ## 🎯 Use Cases
                                                              
                                                               - [ ] 1. **Sales Representatives**: Auto-categorize leads, extract contact info, create follow-up tasks
                                                               - [ ] 2. **Project Managers**: Extract deadlines, assign tasks, update project timelines
                                                               - [ ] 3. **Support Teams**: Prioritize tickets, extract issue details, create resolution tasks
                                                               - [ ] 4. **Executives**: Summarize long emails, extract key decisions, schedule follow-ups
                                                               - [ ] 5. **Administrative Teams**: Organize correspondence, manage scheduling, process documents
                                                              
                                                               - [ ] ## ⚡ Performance
                                                              
                                                               - [ ] - **Average Email Processing**: < 2 seconds
                                                               - [ ] - **Document Analysis**: < 5 seconds per document
                                                               - [ ] - **Batch Processing**: ~100 emails per minute
                                                              
                                                               - [ ] ## 🔐 Privacy & Security
                                                              
                                                               - [ ] - All data processed locally or encrypted in transit
                                                               - [ ] - No email data stored permanently
                                                               - [ ] - Compliance with GDPR and data protection regulations
                                                               - [ ] - API keys never exposed in logs
                                                              
                                                               - [ ] ---
                                                              
                                                               - [ ] **Made with ❤️ using Claude AI**
                                                              
                                                               - [ ] For updates and new features, [Star this repository](https://github.com/yourusername/email-manager-agent/stargazers) ⭐
