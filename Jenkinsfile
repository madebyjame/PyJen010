pipeline {
    agent any

    triggers {
        githubPush()
    }

    environment {
        DEPLOY_DIR = 'C:\\deploy\\PyJen010'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                bat 'python --version'
                bat 'python -m py_compile calculator.py test_calculator.py'
            }
        }

        stage('Test') {
            steps {
                bat 'python -m unittest -v test_calculator.py'
            }
        }

        stage('Deploy') {
            steps {
                bat 'if not exist "%DEPLOY_DIR%" mkdir "%DEPLOY_DIR%"'
                bat 'copy /Y calculator.py "%DEPLOY_DIR%"'
                bat '(echo 10& echo 5) | python "%DEPLOY_DIR%\\calculator.py"'
            }
        }
    }

    post {
        success {
            echo 'Build, test and deploy completed'
        }
        failure {
            echo 'Pipeline failed'
        }
    }
}
